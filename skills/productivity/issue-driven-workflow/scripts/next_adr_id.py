#!/usr/bin/env python3
"""Scan docs/adr/ to compute the next 4-digit ADR ID and list existing Accepted ADRs."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ADR_FILENAME_RE = re.compile(r"^(\d{4})-.*\.md$")
STATUS_RE = re.compile(r"^\s*-\s*\*\*Status\*\*:\s*(.+?)(?:<!--.*-->)?\s*$", re.IGNORECASE)
TITLE_RE = re.compile(r"^#\s+(.+)$")


def parse_adr(path: Path) -> dict[str, str]:
    title = path.stem
    status = "Unknown"
    try:
        for line in path.read_text(encoding="utf-8").splitlines()[:30]:
            if title == path.stem:
                m_title = TITLE_RE.match(line)
                if m_title:
                    title = m_title.group(1).strip()
            m_status = STATUS_RE.match(line)
            if m_status:
                status = m_status.group(1).strip()
                break
    except OSError:
        pass
    return {"file": path.name, "title": title, "status": status}


def scan_adrs(adr_dir: Path) -> dict:
    max_id = 0
    adrs: list[dict[str, str]] = []

    if adr_dir.exists() and adr_dir.is_dir():
        for path in sorted(adr_dir.iterdir()):
            if not path.is_file():
                continue
            m = ADR_FILENAME_RE.match(path.name)
            if not m:
                continue
            num = int(m.group(1))
            if num > max_id:
                max_id = num
            adrs.append(parse_adr(path))

    accepted = [a for a in adrs if a["status"].lower().startswith("accepted")]
    return {
        "adr_dir": str(adr_dir),
        "next_id": f"{max_id + 1:04d}",
        "total": len(adrs),
        "accepted": accepted,
        "all": adrs,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute next ADR ID and list existing ADRs.")
    parser.add_argument("--dir", default="docs/adr", help="ADR directory path (default: docs/adr)")
    parser.add_argument("--list-only", action="store_true", help="Only print Accepted ADRs")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    result = scan_adrs(Path(args.dir))

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    if not args.list_only:
        print(f"Next ADR ID: {result['next_id']} (dir: {result['adr_dir']})")

    if result["accepted"]:
        print("\nExisting Accepted ADRs (check for conflicts / superseding):")
        for item in result["accepted"]:
            print(f"  - {item['file']}: {item['title']} [{item['status']}]")
    else:
        print("\nNo existing Accepted ADRs found.")


if __name__ == "__main__":
    main()
