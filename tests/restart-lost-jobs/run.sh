#!/usr/bin/env bash
# Tests restart_lost_jobs.py on a fake gh (fake-gh/gh): only runs whose
# every unfinished job never got a runner are restarted.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export PATH="$here/fake-gh:$PATH" FAKE_GH_LOG="$tmp/restarted"
touch "$FAKE_GH_LOG"
python3 "$here/../../actions/restart-lost-jobs/restart_lost_jobs.py" --repo o/r > "$tmp/out"
cat > "$tmp/want" <<'EOF'
- [test, lost](https://example.test/1): restarted, attempt 2: mac
- [test, tired](https://example.test/6): no runner after 12 attempts, left as it is: mac
- [test-slow, main](https://example.test/8): restarted, attempt 3: mac a, mac b
EOF
diff "$tmp/want" "$tmp/out"
diff <(printf '1\n8\n') "$FAKE_GH_LOG"
echo "ok"
