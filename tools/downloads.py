#!/usr/bin/env python3
"""Sum the download count GitHub keeps on every release asset.

This is the only download statistic that exists without measuring visitors:
GitHub increments it whenever the disk image is fetched, so the site can show
a real number while collecting nothing about anyone. It counts downloads, not
people — the same person downloading twice counts twice, and a Homebrew cask or
the in-app updater's link count too.

Usage (the workflow does this, you rarely will):

    gh api "repos/OWNER/REPO/releases?per_page=100" --paginate > /tmp/releases.json
    python3 tools/downloads.py /tmp/releases.json > docs/downloads.json
"""

from __future__ import annotations

import datetime
import json
import sys


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: downloads.py <releases.json>", file=sys.stderr)
        return 2

    with open(sys.argv[1], encoding="utf-8") as handle:
        releases = json.load(handle)

    rows = []
    total = 0
    for release in releases:
        count = sum(int(asset.get("download_count", 0)) for asset in release.get("assets", []))
        total += count
        rows.append({"version": release.get("tag_name", "?"), "downloads": count})

    rows.sort(key=lambda row: row["version"])
    document = {
        "total": total,
        "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "releases": rows,
    }
    json.dump(document, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
