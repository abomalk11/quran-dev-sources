#!/usr/bin/env python3
"""Refresh the live catalogs this skill is built from. Stdlib only.

Usage: python3 refresh_catalog.py [out_dir]
Writes directory.json (beta.quran.tech) and fanar.json (cms.itqan.dev open assets)
and prints counts by type so you can see what changed since the snapshot.
"""
import json, sys, urllib.request, collections, os

UA = {"User-Agent": "quran-dev-sources-skill"}

def get(url):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())

def directory():
    docs, page = [], 1
    while True:
        d = get("https://quran-tech-beta-api.itqan.dev/api/resources?limit=100&page=%d&depth=1"
                "&where%%5Bstatus%%5D%%5Bequals%%5D=published" % page)
        docs += d["docs"]
        if not d.get("hasNextPage"):
            return docs
        page += 1

def fanar():
    out, page = [], 1
    while True:
        d = get("https://api.cms.itqan.dev/cms-api/assets/?is_open_access=true&page=%d&lang=en" % page)
        out += d["results"]
        if not d["results"] or len(out) >= d["count"]:
            return out
        page += 1

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    dr, fa = directory(), fanar()
    json.dump(dr, open(os.path.join(out, "directory.json"), "w"), ensure_ascii=False)
    json.dump(fa, open(os.path.join(out, "fanar.json"), "w"), ensure_ascii=False)
    print("directory:", len(dr), dict(collections.Counter(d["type"] for d in dr)))
    print("fanar:", len(fa), dict(collections.Counter(a["category"] for a in fa)))
