"""Lists the old releases a product's backward compatibility tests run:
the prod releases of every remote config version folder
(remote-config/<product>/<NNN>/assign.jsonc, the "prod" list), from the
oldest one backward compatibility covers (--since, a yyyy-mm-dd tag) on,
as a JSON array sorted by tag, for a job matrix; and the channels to run
them on: one per config file (<channel>-channel.jsonc) in the folders
those releases read, as a JSON array sorted by name.

Those are the releases users may have installed: each is checked out by
its tag and runs its own tests with the checkout's current remote config,
reading its own version folder (the website repo's CLAUDE.md, Backward
compatibility and Remote updates). Every folder counts, not only the
newest: a new version folder has no prod release until its first
promotion, while the releases of older ones still read theirs.
"""

import argparse
import json
import re
import sys
from pathlib import Path

VERSION = re.compile(r"^[0-9]{3,}$")
TAG = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")


def strip_comments(text: str) -> str:
    """JSONC to JSON: removes // and /* */ comments outside strings (as
    check-remote-config's)."""
    out = []
    i, n = 0, len(text)
    in_string = False
    while i < n:
        c = text[i]
        if in_string:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if c == '"':
                in_string = False
            i += 1
        elif c == '"':
            in_string = True
            out.append(c)
            i += 1
        elif text.startswith("//", i):
            while i < n and text[i] != "\n":
                i += 1
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            if end < 0:
                raise ValueError("a /* comment isn't closed")
            i = end + 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", required=True)
    parser.add_argument("--product", required=True)
    parser.add_argument("--since", required=True)
    args = parser.parse_args()

    if not TAG.match(args.since):
        print(f"::error::since: {args.since!r} isn't a release tag (yyyy-mm-dd).")
        return 1
    product = Path(args.folder) / args.product
    versions = sorted(
        (p for p in product.glob("*") if p.is_dir() and VERSION.match(p.name)),
        key=lambda p: int(p.name),
    )
    if not versions:
        print(f"::error::No version folder in {product} (such as {product}/001).")
        return 1
    releases: list[str] = []
    channels: set[str] = set()
    for version in versions:
        assign = version / "assign.jsonc"
        try:
            value = json.loads(strip_comments(assign.read_text(encoding="utf-8")))
        except (OSError, ValueError) as e:
            print(f"::error file={assign}::Can't read it: {e}")
            return 1
        found = [t for t in value.get("prod", []) if TAG.match(t) and t >= args.since]
        if found:
            releases += found
            channels |= {f.name.removesuffix("-channel.jsonc") for f in version.glob("*-channel.jsonc")}
    releases.sort()
    if not releases:
        print(f"::error::No prod release from {args.since} on in {product}.")
        return 1
    json_text = json.dumps(releases, separators=(",", ":"))
    channels_text = json.dumps(sorted(channels), separators=(",", ":"))
    print(f"Releases to test, from {product}: {json_text}, on channels {channels_text}")
    print(f"releases={json_text}")
    print(f"channels={channels_text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
