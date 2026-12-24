"""Restarts the jobs that never got a runner (action.yaml says the rules)."""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone

LOST = "was not acquired by Runner"
# Runs started longer ago are left alone: a newer daily run has replaced
# them, or people have seen them.
MAX_AGE = timedelta(hours=24)
# Attempts of one run, after which it stays red for people to look at.
MAX_ATTEMPTS = 12
FINE = ("success", "skipped", "neutral")


def api(path: str, *args: str) -> str:
    r = subprocess.run(["gh", "api", *args, path], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{path}: {r.stderr.strip() or r.stdout.strip()}")
    return r.stdout


def pages(path: str, key: str) -> list[dict]:
    """Every item of a paged list."""
    out: list[dict] = []
    for page in range(1, 11):
        items = json.loads(api(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}"))[key]
        out += items
        if len(items) < 100:
            break
    return out


def lost(repo: str, job: dict) -> bool:
    """Whether a job was cancelled for want of a runner. Its annotations say
    so; a job someone, or a newer run, cancelled has others."""
    if job["conclusion"] not in ("cancelled", "failure") or job.get("runner_name"):
        return False
    notes = json.loads(api(f"repos/{repo}/check-runs/{job['id']}/annotations"))
    return any(LOST in (n.get("message") or "") for n in notes)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--repo", required=True)
    repo = p.parse_args().repo
    since = (datetime.now(timezone.utc) - MAX_AGE).strftime("%Y-%m-%dT%H:%M:%SZ")
    runs = pages(f"repos/{repo}/actions/runs?created=%3E%3D{since}", "workflow_runs")
    newest: dict[tuple, str] = {}
    for r in runs:
        key = (r["workflow_id"], r["head_branch"])
        newest[key] = max(newest.get(key, ""), r["created_at"])
    problems = restarted = 0
    for r in runs:
        name = f"[{r['name']}, {r['head_branch']}]({r['html_url']})"
        if r["status"] != "completed" or r["conclusion"] in FINE:
            continue
        # Its concurrency group would cancel the newer one.
        if r["created_at"] < newest[(r["workflow_id"], r["head_branch"])]:
            continue
        try:
            jobs = [j for j in pages(f"repos/{repo}/actions/runs/{r['id']}/jobs", "jobs") if j["conclusion"] not in FINE]
            if not jobs or not all(lost(repo, j) for j in jobs):
                continue
            names = ", ".join(j["name"] for j in jobs)
            if r["run_attempt"] >= MAX_ATTEMPTS:
                print(f"- {name}: no runner after {r['run_attempt']} attempts, left as it is: {names}")
                continue
            try:
                api(f"repos/{repo}/actions/runs/{r['id']}/rerun-failed-jobs", "--method", "POST")
            except RuntimeError:
                # Someone restarted it meanwhile.
                if json.loads(api(f"repos/{repo}/actions/runs/{r['id']}"))["status"] != "completed":
                    continue
                raise
            restarted += 1
            print(f"- {name}: restarted, attempt {r['run_attempt'] + 1}: {names}")
        except RuntimeError as e:
            problems += 1
            print(f"- {name}: {e}")
    if not restarted:
        print("No job to restart.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
