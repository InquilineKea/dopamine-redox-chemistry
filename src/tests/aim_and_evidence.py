"""The front page and README have to say both what the project is for and what is not shown yet.

A Dec 28 rewrite kept the second and dropped the first. Run: python3 src/tests/aim_and_evidence.py
"""
import html, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]

def words(path):
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", (ROOT / path).read_text(encoding="utf-8"), flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t)))

page, readme = words("docs/index.html"), words("README.md")
AIM = {
    "docs/index.html": (page, ["Make dopamine less toxic, so drive lasts a lifetime", "This is for everyone who ages, not only people with low NQO1"]),
    "README.md": (readme, ["The goal is to make dopamine less neurotoxic, for everyone"]),
}
EVIDENCE = {
    "docs/index.html": (page, ["Preserving dopamine function with age is a hypothesis, not a demonstrated outcome"]),
    "README.md": (readme, ["effects on motivation and aging are not established"]),
}
missing = [f"{f}: {kind} missing: {s}" for kind, table in (("aim", AIM), ("evidence limit", EVIDENCE)) for f, (t, lines) in table.items() for s in lines if s not in t]
assert not missing, "\n".join(missing)
# The aim has to be visible without opening a folded section.
masthead = (ROOT / "docs/index.html").read_text(encoding="utf-8")
assert masthead.index('id="aim"') < masthead.index("<details"), "the aim is inside or below a folded section"
print("PASS: stated aim and evidence limits both present")
