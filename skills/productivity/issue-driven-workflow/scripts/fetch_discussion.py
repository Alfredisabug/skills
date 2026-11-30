#!/usr/bin/env python3
"""Fetch GitHub or GitLab Issue / PR / MR discussions with bot & CI noise filtered out."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys

BOT_SUFFIXES = ("[bot]", "-bot", "_bot")
BOT_EXACT = {
    "dependabot",
    "renovate",
    "github-actions",
    "gitlab-bot",
    "codecov",
    "sonarcloud",
    "netlify",
    "vercel",
}
MAX_BODY_CHARS = 4000


def run_cmd(cmd: list[str]) -> str:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({' '.join(cmd)}): {proc.stderr.strip()}")
    return proc.stdout


def detect_platform() -> str:
    url = run_cmd(["git", "remote", "get-url", "origin"]).strip().lower()
    if "github.com" in url:
        return "github"
    if "gitlab" in url:
        return "gitlab"
    raise RuntimeError(
        f"Cannot auto-detect platform from origin URL: {url}. Use --platform github|gitlab."
    )


def is_bot(author: str) -> bool:
    name = (author or "").strip().lower()
    if not name:
        return False
    if name in BOT_EXACT:
        return True
    return any(name.endswith(s) for s in BOT_SUFFIXES)


def clean_body(text: str) -> str:
    text = (text or "").strip()
    # Collapse huge fenced log blocks (> 40 lines)
    def _trim_fence(match: re.Match) -> str:
        block = match.group(0)
        lines = block.splitlines()
        if len(lines) > 40:
            return "\n".join(lines[:10] + [f"... ({len(lines) - 15} lines omitted) ..."] + lines[-5:])
        return block

    text = re.sub(r"```[\s\S]*?```", _trim_fence, text)
    if len(text) > MAX_BODY_CHARS:
        text = text[:MAX_BODY_CHARS] + "\n... [truncated]"
    return text


def fetch_github(kind: str, item_id: str) -> dict:
    subcmd = "issue" if kind == "issue" else "pr"
    fields = "number,title,url,state,labels,body,comments"
    if kind == "pr":
        fields += ",reviews"
    raw = run_cmd(["gh", subcmd, "view", item_id, "--json", fields])
    data = json.loads(raw)

    comments = []
    for c in data.get("comments", []):
        author = (c.get("author") or {}).get("login", "unknown")
        if is_bot(author):
            continue
        body = clean_body(c.get("body", ""))
        if body:
            comments.append({"author": author, "createdAt": c.get("createdAt", ""), "body": body})

    for r in data.get("reviews", []):
        author = (r.get("author") or {}).get("login", "unknown")
        if is_bot(author):
            continue
        body = clean_body(r.get("body", ""))
        if body:
            comments.append({
                "author": f"{author} (review:{r.get('state', '')})",
                "createdAt": r.get("submittedAt", ""),
                "body": body,
            })

    return {
        "platform": "github",
        "kind": kind,
        "id": str(data.get("number", item_id)),
        "title": data.get("title", ""),
        "url": data.get("url", ""),
        "state": data.get("state", ""),
        "labels": [lb.get("name", "") for lb in data.get("labels", [])],
        "body": clean_body(data.get("body", "")),
        "comments": comments,
    }


def fetch_gitlab(kind: str, item_id: str) -> dict:
    subcmd = "issue" if kind == "issue" else "mr"
    raw = run_cmd(["glab", subcmd, "view", item_id, "--comments", "--output", "json"])
    data = json.loads(raw)

    comments = []
    for n in data.get("notes", data.get("comments", [])) or []:
        if n.get("system"):
            continue
        author = (n.get("author") or {}).get("username", "unknown")
        if is_bot(author):
            continue
        body = clean_body(n.get("body", ""))
        if body:
            comments.append({"author": author, "createdAt": n.get("created_at", ""), "body": body})

    return {
        "platform": "gitlab",
        "kind": kind,
        "id": str(data.get("iid", item_id)),
        "title": data.get("title", ""),
        "url": data.get("web_url", ""),
        "state": data.get("state", ""),
        "labels": data.get("labels", []) or [],
        "body": clean_body(data.get("description", "")),
        "comments": comments,
    }


def format_markdown(item: dict) -> str:
    labels = ", ".join(item["labels"]) if item["labels"] else "none"
    lines = [
        f"## [{item['platform'].upper()} {item['kind'].upper()} #{item['id']}] {item['title']}",
        f"- **URL**: {item['url']}",
        f"- **State**: {item['state']} | **Labels**: {labels}",
        "",
        "### Description",
        item["body"] or "(empty)",
        "",
        f"### Filtered Human Comments ({len(item['comments'])})",
    ]
    if not item["comments"]:
        lines.append("(no human comments)")
    else:
        for idx, c in enumerate(item["comments"], 1):
            lines.append(f"\n#### {idx}. @{c['author']} ({c['createdAt']})")
            lines.append(c["body"])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch GitHub/GitLab Issue and PR/MR discussions with bot noise filtered out."
    )
    parser.add_argument("--platform", choices=["github", "gitlab"], help="Override auto-detected platform")
    parser.add_argument("--issue", help="Issue number/IID")
    parser.add_argument("--pr", help="GitHub Pull Request number")
    parser.add_argument("--mr", help="GitLab Merge Request IID")
    parser.add_argument("--json", action="store_true", help="Output raw filtered JSON")
    args = parser.parse_args()

    if not any([args.issue, args.pr, args.mr]):
        parser.error("Provide at least one of --issue, --pr, or --mr.")

    try:
        platform = args.platform or detect_platform()
        fetcher = fetch_github if platform == "github" else fetch_gitlab
        results = []
        if args.issue:
            results.append(fetcher("issue", args.issue))
        if args.pr:
            results.append(fetcher("pr", args.pr))
        if args.mr:
            results.append(fetcher("mr", args.mr))
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print("\n\n---\n\n".join(format_markdown(r) for r in results))


if __name__ == "__main__":
    main()
