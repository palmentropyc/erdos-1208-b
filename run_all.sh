#!/bin/sh
# Runs all checks (about 5 seconds). Non-zero exit status if one fails.
# PYTHON=/path/to/python sh run_all.sh chooses the interpreter (Python 3.8 or newer, no packages).
cd "$(dirname "$0")" || exit 1
PY=${PYTHON:-python3}
mkdir -p logs
st=0
for f in check_exponents check_lemmas check_geometry; do
  if "$PY" "code/$f.py" > "logs/$f.log" 2>&1; then echo "ok   $f"; else echo "FAIL $f"; st=1; fi
done
exit $st
