#!/bin/bash
# Tests actions/publish-pre-release/referenced_tags.py on the repos-janitor
# fixture org (its fake gh answers the same calls): the release tags of a
# repo that some remote config there names. Used by actions-test.yaml.
set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
repo="$here/../.."
export PATH="$repo/tests/repos-janitor/fake-gh:$PATH" FAKE_GH_ORG="$repo/tests/repos-janitor/org"
failures=0
check() {
  local out
  # check [--by-tag] <repo> <expected>
  local args=("$@") expected="${@: -1}"
  unset 'args[${#args[@]}-1]'
  out="$(python3 "$repo/actions/publish-pre-release/referenced_tags.py" "${args[@]}" 2>&1 | tr '\n' ' ')"
  if [[ "$out" != "$expected" ]]; then
    echo "FAIL: ${args[*]}: expected \"$expected\", got \"$out\""; failures=$((failures + 1))
  else
    echo "ok: ${args[*]}"
  fi
}
# logix-ide's 001/dev-channel.jsonc names engine 2026-11-10, its prod-channel.jsonc
# 2026-11-01; nothing names the IDE.
check openlogix/logix-engine "2026-11-01 2026-11-10 "
# Named by logix-ide's dev-channel.jsonc and prod-channel.jsonc, logix-engine's
# dev-channel.jsonc and logix-studio's, which names newest (2026-11-12).
check openlogix/logix-catalog "2026-11-01 2026-11-05 2026-11-12 2026-11-30 "
# By tag only: logix-studio's newest names no tag.
check --by-tag openlogix/logix-catalog "2026-11-01 2026-11-05 2026-11-30 "
check openlogix/logix-core "2026-11-03 "
check openlogix/logix-ide ""
[[ $failures -eq 0 ]] || exit 1
echo "All referenced-tags tests passed."
