#!/usr/bin/env python3
"""Refreshes the "latest release" block of README.md from the GitHub API.

Only the text between <!--RELEASE:START--> and <!--RELEASE:END--> is touched.
If the API is unreachable the README is left as it is (exit code 0), so the
scheduled workflow never turns red because of a temporary network error.

Usage:  python3 scripts/update_readme.py [--readme README.md] [--from-json FILE]
Env:    RELEASE_REPO  (default C4-Labs/headless-lab)   GITHUB_TOKEN (optional)
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

START, END = "<!--RELEASE:START-->", "<!--RELEASE:END-->"
REPO = os.environ.get("RELEASE_REPO", "C4-Labs/headless-lab")


def fetch_latest(repo):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/releases/latest",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme-updater"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def render(release, repo=REPO):
    tag = release["tag_name"]
    url = release.get("html_url") or f"https://github.com/{repo}/releases/tag/{tag}"
    name = repo.split("/")[-1]
    line = f"**Última release do {name}:** [{tag}]({url})"
    published = (release.get("published_at") or "")[:10]
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", published):
        y, m, d = published.split("-")
        line += f" · {d}/{m}/{y}"
    return line


def replace_block(text, block):
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if not pattern.search(text):
        raise ValueError(f"markers {START} / {END} not found in the README")
    return pattern.sub(lambda _m: f"{START}\n{block}\n{END}", text, count=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--readme", default="README.md")
    ap.add_argument("--from-json", help="read the release JSON from a file instead of calling the API (tests)")
    a = ap.parse_args()
    try:
        if a.from_json:
            with open(a.from_json, encoding="utf-8") as fh:
                release = json.load(fh)
        else:
            release = fetch_latest(REPO)
        block = render(release)
    except (urllib.error.URLError, TimeoutError, KeyError, ValueError, json.JSONDecodeError, OSError) as exc:
        print(f"[!] could not read the latest release ({exc}); README left unchanged", file=sys.stderr)
        return 0
    with open(a.readme, encoding="utf-8") as fh:
        old = fh.read()
    try:
        new = replace_block(old, block)
    except ValueError as exc:
        print(f"[-] {exc}", file=sys.stderr)
        return 1
    if new == old:
        print("[=] no change")
        return 0
    with open(a.readme, "w", encoding="utf-8") as fh:
        fh.write(new)
    print(f"[+] updated: {block}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
