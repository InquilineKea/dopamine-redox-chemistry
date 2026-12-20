#!/usr/bin/env python3
"""Stdlib-only checks for the public redox site and its curated sources."""
import argparse
import json
import math
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.references, self.edges, self.nodes = [], [], set(), set()
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if 'id' in props:
            self.ids.append(props['id'])
        for k in ('href', 'src', 'poster'):
            if props.get(k):
                self.references.append(props[k])
        if 'data-edge' in props:
            self.edges.add(props['data-edge'])
        if 'data-node' in props:
            self.nodes.add(props['data-node'])

def verify(root):
    errors = []
    counts = dict(pages_checked=0, branches=0, branch_source_links=0, notebook_entries=0,
                  notebook_repo_links=0, page_local_links=0, numeric_checks=0,
                  queue_entries=0)

    def check(valid, message):
        if not valid:
            errors.append(message)

    def source(path):
        p = root / path
        check(p.resolve().is_relative_to(root) and p.exists(), f'Missing or out-of-tree source: {path}')
        return p

    def obj(path):
        return json.loads(source(path).read_text(encoding='utf-8'))

    prefix = 'src/analysis/pathway-gap-review/'
    docs_root = root / 'docs'
    tracked = sorted(p.relative_to(docs_root).as_posix() for p in docs_root.rglob('*.html'))
    counts['pages_checked'] = len(tracked)
    pages = {name: Page(source(f'docs/{name}')) for name in tracked}
    s = source('docs/evidence-map.html').read_text(encoding='utf-8')
    inline = re.search(r'<script\b(?=[^>]*\bid="data")(?=[^>]*\btype="application/json")[^>]*>([\s\S]*?)</script>', s)
    if inline is None:
        raise ValueError('Missing inline branch data')
    data = json.loads(inline[1])
    branches = {b['id']: b for b in data['branches']}
    counts['branches'] = len(branches)
    check(len(branches) == len(data['branches']), 'Duplicate branch id')
    layers = {a['id'] for a in data['layers']}
    check({'experimental', 'endpoint', 'verified_path', 'md_ensemble'} <= layers, 'Evidence layers missing')
    for b in branches.values():
        k = b['id']
        check(bool(b['layers']) and set(b['layers']) <= layers, f'{k}: invalid evidence layer')
        for field in ('what_disappears', 'what_forms', 'what_was_tested'):
            check(bool(b.get(field)), f'{k}: empty {field}')
        for field in ('summary', 'does_not_establish', 'source_files'):
            check(bool(b['what_was_tested'].get(field)), f'{k}: missing tested {field}')
        if b.get('is_negative_or_retracted'):
            check('verified_path' not in b['layers'], f'{k}: rejected work marked verified')
        for c in b['external_context']:
            host = urlsplit(c['url']).hostname or ''
            if host.endswith('wordpress.com'):
                check('experimental' not in b['layers'],
                      f'{k}: WordPress context on experimental branch; cite the primary study separately')
        for path in b['what_was_tested']['source_files']:
            source(path)
            counts['branch_source_links'] += 1
    check(pages['evidence-map.html'].edges <= branches.keys(), 'Rendered map has unknown edge')

    notebook = obj('src/data/external_nqo1_wp_manifest.json')
    entries = notebook['entries']
    counts['notebook_entries'] = len(entries)
    check(len({e['id'] for e in entries}) == len(entries), 'Duplicate notebook id')
    check(len({e['url'] for e in entries}) == len(entries), 'Duplicate notebook URL')
    check(notebook['toggle_policy']['never_promote_computational_tiers'] is True, 'Provenance policy missing')
    for e in entries:
        h = urlsplit(e['url'])
        check(h.scheme == 'https' and h.hostname == 'nqo1.wordpress.com', f"{e['id']}: invalid origin")
        check(e['evidence_tier'] in notebook['allowed_evidence_tiers'], f"{e['id']}: unknown evidence tier")
        check(e['experimental_evidence_toggle_eligible'] is False and e['verified_primary_citation'] is False,
              f"{e['id']}: external notebook entry promoted instead of separately citing a primary paper")
        check(bool(e['linked_repo_paths']), f"{e['id']}: no repository link")
        for path in e['linked_repo_paths']:
            source(path)
            counts['notebook_repo_links'] += 1

    by_id = {e['id']:e for e in entries}
    for b in branches.values():
        for q in b.get('notebook_context', []):
            e = by_id.get(q['manifest_id'])
            check(e is not None and e['url'] == q['url']
                  and e['evidence_tier'] == q['badge']
                  and e['experimental_evidence_toggle_eligible'] is False,
                  f"{b['id']}: notebook context missing or mismatched in manifest")
    queue = obj(prefix+'QUEUE_POLICY.json')
    check(len({q['id'] for q in queue['queues']}) == len(queue['queues']), 'Duplicate queue id')
    check([q['id'] for q in queue['md_queue']] == ['MD-3', 'MD-1', 'MD-2'], 'MD sequence changed without policy update')
    for it in queue['queues']:
        check(it['disposition'] in {'prune', 'freeze', 'bounded', 'keep'} and bool(it['gate']),
              f"{it['id']}: missing decision or reopening gate")
        source(it['path'])
        counts['queue_entries'] += 1

    for n, p in pages.items():
        check(len(p.ids) == len(set(p.ids)), f'{n}: duplicate HTML ids')
        for ref in p.references:
            u = urlsplit(ref)
            if u.scheme in {'data', 'mailto', 'tel'} or u.netloc:
                continue
            page_path = docs_root / n
            target = (page_path.parent / unquote(u.path)).resolve() if u.path else page_path.resolve()
            if target.is_dir():
                target /= 'index.html'
            check(target.is_relative_to(root) and target.exists(), f'{n}: broken local link {ref}')
            counts['page_local_links'] += 1
            if u.fragment and target.is_relative_to(docs_root):
                rel = target.relative_to(docs_root).as_posix()
                if rel in pages:
                    allowed = set(pages[rel].ids)
                    if rel == 'evidence-map.html':
                        allowed |= branches.keys()  # map inspector resolves fragment via its data
                    check(unquote(u.fragment) in allowed, f'{n}: unrecognized fragment {ref}')

    def metric(k, key):
        values = [v['value'] for v in branches[k]['what_was_tested']['metrics'] if key in v['label']]
        if len(values) != 1:
            raise ValueError(f'{k}: expected exactly one displayed metric containing {key!r}')
        return list(map(float, re.findall(r'[+\-]?\d+(?:\.\d+)?', values[0].replace('−','-'))))

    def near(actual, expected, label):
        check(math.isclose(actual, expected, rel_tol=0, abs_tol=0.011),
              f'{label}: source/display mismatch ({actual} vs {expected})')
        counts['numeric_checks'] += 1

    def nested(path, field):
        return json.loads(obj(path)['files'][field])

    dh = nested('src/analysis/sulfur-donor-panel/lipoate-thiol-controls-evidence.json', 'controls/panel_results.json')
    values = dh['pbe']['electronic_kcal_mol']
    first, second, net = metric('dhla_ac_reduction', 'Archived distal PBE')
    near(first, values['1H_archived_distal'], 'DHLA first H')
    near(net, values['2H_archived'], 'DHLA net two H')
    near(second, values['2H_archived']-values['1H_archived_distal'], 'DHLA formal second H')
    gst = nested('src/analysis/redox-mechanism-notes/mapped-pathway-pilots/glutathionyl-reoxidation-step-probe.json',
                 'gst_step_probe/step_exchange.json')
    for val, state in zip(metric('gstm2_c4_conjugate', 'Net 2-H formal exchange')[:2], ('frozen', 'relaxed')):
        near(val, gst['summary'][state]['net'], f'GSTM2 formal exchange {state}')
    dp = obj('src/analysis/redox-mechanism-notes/dopal-pbe-endpoints.json')['data']
    near(metric('dopal_dopac_branch', 'DOPAC carboxylate 2-H')[1], dp['DOPAC_carboxylate']['DE'], 'DOPAC carboxylate PBE')
    near(metric('dopal_dopac_branch', 'DOPAC neutral acid 2-H')[1], dp['DOPAC_acid']['DE'], 'DOPAC acid PBE')
    hydrate=obj('src/analysis/redox-mechanism-notes/dopal-covalent-hydrate-pbe.json')
    near(metric('dopal_dopac_branch', 'Covalent DOPAL hydrate')[0],
         hydrate['delta_e_kcal_per_mol']['DOPAL_hydrate'], 'DOPAL covalent-hydrate PBE')
    index=source('docs/index.html').read_text(encoding='utf-8')
    for anchor in ('masthead','case-leads','branch-map','case-dhla','case-gstm2',
                   'negative-and-retracted','motion-gallery','external-notebook-notes'):
        check(anchor in pages['index.html'].ids, f'Homepage missing section {anchor}')
    check('evidence-map.html?embed=1' in index,'Homepage does not embed the shared branch map')
    check(len(pages['evidence-map.html'].edges) <= 13, 'SVG contains more than 13 interactive arrows')
    return errors, counts

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    ns = ap.parse_args()
    try:
        errors, counts = verify(ns.root.resolve())
    except (OSError, ValueError, KeyError, TypeError, IndexError) as ex:
        ap.exit(1, f'Invalid site or provenance data: {ex}\n')
    for e in errors:
        print('ERROR:', e)
    print(('FAIL' if errors else 'PASS') + ': ' + ', '.join(f'{k}={v}' for k,v in counts.items()))
    return int(bool(errors))

if __name__ == '__main__':
    raise SystemExit(main())
