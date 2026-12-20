#!/bin/bash
set -u
cd "$(dirname "$0")"
exec 8>job.lock
flock -w 480 8 || exit 1
test ! -f workspace-retry.started || exit 0
date -u +%FT%TZ >workspace-retry.started
export PYTHONPATH="$PWD/../deps" OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
run(){
 local k="$1-$2"
 test -s "$k.json" && return 0
 local tdir
 tdir="$(mktemp -d "$PWD/scratch.XXXXXXXX")"
 TMPDIR="$tdir" PYSCF_TMPDIR="$tdir" timeout -k 12 420 python -u hybrid.py "$1" "$2" >"$k.workspace.log" 2>&1
 echo "$?" > "$k.workspace.exit"
 rm -rf -- "$tdir"
}
run far entrance
run far transferred
run radical entrance
run thiolate entrance
if python gate.py; then run near entrance; run near transferred; fi
date -u +%FT%TZ >workspace-retry.finished
