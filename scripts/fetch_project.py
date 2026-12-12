#!/usr/bin/env python3
"""Download the public assets (prompts, models, references) of one Higgsfield community project.

Usage: python3 fetch_project.py <username> <slug> [out.jsonl]
Example: python3 fetch_project.py nue_nue listen-to-meh

Reads only what the project page shows publicly. Be polite: one project at a time.
"""
import json, sys, time, urllib.request, urllib.parse

BASE = "https://fnf-api-gw.higgsfield.ai/fnf/"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    user, slug = sys.argv[1], sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else f"{user}__{slug}.jsonl"
    pub = get(f"project-publications/{user}/{urllib.parse.quote(slug)}")
    folder = pub.get("snapshot_folder_id") or pub.get("root_folder_id")
    print(pub.get("name"), "-", pub.get("stats", {}).get("generations_count"), "generations")
    cursor, n = None, 0
    with open(out, "w", encoding="utf-8") as f:
        f.write(json.dumps({"publication": pub}, ensure_ascii=False) + "\n")
        while True:
            q = f"folders/{folder}/items/v2?include_subfolders=true&size=50" + (f"&cursor={cursor}" if cursor else "")
            page = get(q)
            for item in page.get("items", []):
                if item.get("type") == "job" and item.get("job"):
                    f.write(json.dumps(item["job"], ensure_ascii=False) + "\n")
                    n += 1
            cursor = page.get("cursor")
            if not cursor or not page.get("items"):
                break
            time.sleep(0.3)
    print("saved", n, "generations to", out)

if __name__ == "__main__":
    main()
