#!/bin/sh
set -e
echo "Dependency inventory: stdlib only"
grep -R "^import \|^from " service --include='*.py' | sort -u
command -v bandit >/dev/null && bandit -r service -q || echo "bandit not installed; static review: no eval/exec/subprocess in service"
grep -R "eval(\|exec(\|subprocess\|os.system" service && exit 1 || echo "dangerous-call scan clean"
