#!/usr/bin/env bash
# Tests plan_macs.py on a clone with only its last commit, as CI's checkout.
set -euo pipefail
script="$(cd "$(dirname "$0")/../.." && pwd)/actions/plan-macs/plan_macs.py"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
failed=0

# expect <name> <expected exclude> <changed file> <arguments...>
expect() {
  local name=$1 want=$2 file=$3 before got
  shift 3
  rm -rf "$tmp/origin" "$tmp/clone"
  git init -q -b main "$tmp/origin"
  git -C "$tmp/origin" config uploadpack.allowAnySHA1InWant true
  git -C "$tmp/origin" commit -q --allow-empty -m base
  before="$(git -C "$tmp/origin" rev-parse HEAD)"
  # A pull request's merge commit: its base first.
  git -C "$tmp/origin" checkout -q -b change
  mkdir -p "$tmp/origin/$(dirname "$file")"
  echo x > "$tmp/origin/$file"
  git -C "$tmp/origin" add -A
  git -C "$tmp/origin" commit -q -m change
  git -C "$tmp/origin" checkout -q main
  git -C "$tmp/origin" merge -q --no-ff -m merge change
  git clone -q --depth 1 "file://$tmp/origin" "$tmp/clone"
  got="$(cd "$tmp/clone" && python3 "$script" --before "${BEFORE:-$before}" "$@" 2>"$tmp/why")"
  if [[ "$got" == "exclude=$want" ]]; then
    echo "ok   $name: $(cat "$tmp/why")"
  else
    echo "FAIL $name: $got, expected $want ($(cat "$tmp/why"))"
    failed=1
  fi
}

both='["dev","prod"]'
one='[{"os":"macos-15"},{"os":"macos-26","channel":"prod"}]'
test=(--kind test --macs "macos-15 macos-26" --channels "$both")
compat=(--kind compat --macs macos-15 --channels "$both")
expect "a pull request" "$one" src/a.rs "${test[@]}" --event pull_request
expect "a pull request, dev config" "$one" remote-config/x/003/dev-channel.jsonc "${test[@]}" --event pull_request
expect "a pull request, prod config" "[]" remote-config/x/003/prod-channel.jsonc "${test[@]}" --event pull_request
expect "a pull request, a promotion" "[]" remote-config/x/003/assign.jsonc "${test[@]}" --event pull_request
expect "a pull request, a workflow" "[]" .github/workflows/test.yaml "${test[@]}" --event pull_request
expect "a pull request, prod alone" '[{"os":"macos-15"}]' src/a.rs --kind test --macs "macos-15 macos-26" --channels '["prod"]' --event pull_request
expect "a push to main" "[]" src/a.rs "${test[@]}" --event push
expect "the daily run" "[]" src/a.rs "${test[@]}" --event schedule
expect "compat, a pull request" '[{"os":"macos-15"}]' remote-config/x/003/dev-channel.jsonc "${compat[@]}" --event pull_request
expect "compat, a push" '[{"os":"macos-15"}]' remote-config/x/003/dev-channel.jsonc "${compat[@]}" --event push
expect "compat, a push of a promotion" "[]" remote-config/x/003/prod-channel.jsonc "${compat[@]}" --event push
expect "compat, by hand" "[]" src/a.rs "${compat[@]}" --event workflow_dispatch
BEFORE=0000000000000000000000000000000000000000 \
  expect "compat, a push with nothing before" "[]" src/a.rs "${compat[@]}" --event push
exit $failed
