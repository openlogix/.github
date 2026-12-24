"""Which macOS jobs a test matrix leaves out (action.yaml says the rules).

Prints `exclude=<JSON>` for GITHUB_OUTPUT, and why on stderr."""

import argparse
import json
import re
import subprocess
import sys

# What needs every job: what users get, and the workflows themselves.
FULL = re.compile(r"^(remote-config/.*(prod-channel|assign|index)\.jsonc|\.github/workflows/.*)$")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def changed_files(event: str, before: str) -> list[str]:
    """The files a pull request or a push changes. CI's checkout has only
    the last commit, so the one to compare with is fetched: a pull request's
    merge commit has its base as first parent."""
    if event == "pull_request":
        git("fetch", "--quiet", "--no-tags", "--depth=2", "origin", git("rev-parse", "HEAD").strip())
        base = "HEAD^1"
    else:
        git("fetch", "--quiet", "--no-tags", "--depth=1", "origin", before)
        base = before
    return git("diff", "--name-only", "--no-renames", base, "HEAD").splitlines()


def plan(kind: str, macs: list[str], channels: list[str], event: str, before: str) -> tuple[list[dict], str]:
    if event not in (("pull_request",) if kind == "test" else ("pull_request", "push")):
        return [], f"every macOS job: a {event} run"
    try:
        files = changed_files(event, before)
    except subprocess.CalledProcessError as e:
        # Too many tests rather than too few.
        return [], f"every macOS job: can't list the changed files ({e.stderr.strip()})"
    full = [f for f in files if FULL.match(f)]
    if full:
        return [], f"every macOS job: {full[0]} changes"
    if kind == "compat":
        return [{"os": m} for m in macs], "no macOS job: the daily run has them"
    channel = "dev" if "dev" in channels else channels[0]
    exclude = [{"os": m} for m in macs[:-1]]
    exclude += [{"os": macs[-1], "channel": c} for c in channels if c != channel]
    return exclude, f"one macOS job, {macs[-1]} on {channel}: main and the daily run have the others"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--kind", choices=["test", "compat"], required=True)
    p.add_argument("--macs", required=True)
    p.add_argument("--channels", required=True)
    p.add_argument("--event", required=True)
    p.add_argument("--before", default="")
    a = p.parse_args()
    macs, channels = a.macs.split(), json.loads(a.channels)
    if not macs or not channels:
        sys.exit("macs and channels must not be empty")
    exclude, why = plan(a.kind, macs, channels, a.event, a.before)
    print(f"Runs {why}.", file=sys.stderr)
    print("exclude=" + json.dumps(exclude, separators=(",", ":")))


if __name__ == "__main__":
    main()
