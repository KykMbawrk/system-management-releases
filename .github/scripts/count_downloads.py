"""Count real downloads of System Management for the README badge.

GitHub counts every download of every release file. This script keeps only the
app itself (.exe files: installer and portable), drops the signed update
manifests that the update server fetches, and subtracts the maintainer's own
release checks listed in .github/download-adjustments.json.
Output: a shields.io endpoint JSON on stdout.
"""
import json
import os
import urllib.request

repo = os.environ["GITHUB_REPOSITORY"]
token = os.environ["GH_TOKEN"]

with open(".github/download-adjustments.json", encoding="utf-8") as f:
    adjust = json.load(f)
default_own = int(adjust.get("defaultPerFile", 0))
per_release = adjust.get("releases", {})

total = 0
page = 1
while True:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/releases?per_page=100&page={page}",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "download-badge"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        releases = json.load(resp)
    if not releases:
        break
    for rel in releases:
        if rel.get("draft"):
            continue
        own = per_release.get(rel["tag_name"], {})
        for asset in rel.get("assets", []):
            name = asset["name"]
            if not name.lower().endswith(".exe"):
                continue
            mine = int(own.get(name, default_own))
            total += max(0, int(asset["download_count"]) - mine)
    page += 1

print(json.dumps({"schemaVersion": 1, "label": "downloads", "message": str(total),
                  "color": "22c55e", "cacheSeconds": 3600}))