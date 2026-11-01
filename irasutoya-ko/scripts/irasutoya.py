#!/usr/bin/env python3
import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

API = "https://irasutoya.euiyun.com"
UA = "irasutoya-ko-skill/1.0 (+https://irasutoya.euiyun.com)"
TERMS = "https://www.irasutoya.com/p/terms.html"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def get_json(path: str) -> dict:
    return json.loads(fetch(API + path))


def meta() -> dict:
    return get_json("/data/meta.json")


def items(ns: list[int], m: dict) -> list[dict]:
    if not ns:
        return []
    data = get_json("/api/items?n=" + ",".join(map(str, ns)))["items"]
    by_n = {i["n"]: i for i in data}
    out = []
    for n in ns:
        i = by_n.get(n)
        if not i:
            continue
        labels = [m["labels"][l] for l in i["labels"] if m["labels"][l]["ja"] != "リクエスト"]
        out.append({
            "n": n,
            "ko": i["ko"],
            "ja": i["ja"],
            "en": i["en"],
            "desc": i["desc"],
            "labels": [l["ko"] for l in labels],
            "post": m["siteUrl"] + i["url"],
            "image": m["imgUrl"] + i["img"],
            "imgCount": i["imgCount"],
        })
    return out


def sized(image: str, size: int) -> str:
    return image.replace("{size}", f"s{size}")


def cmd_search(a, m):
    q = urllib.parse.quote(a.query)
    hits = get_json(f"/api/semantic?q={q}")["hits"]
    score = {n: s for n, s in hits}
    res = items([n for n, _ in hits], m)
    if a.label:
        res = [r for r in res if any(a.label in l for l in r["labels"])]
    for r in res[: a.limit]:
        r["score"] = score[r["n"]]
        r["thumb"] = sized(r.pop("image"), 240)
        print(json.dumps(r, ensure_ascii=False))
    if not res:
        print("no results", file=sys.stderr)


def cmd_get(a, m):
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    res = items(a.ids, m)

    def download(r):
        path = out / f"irasutoya_{r['n']}.png"
        path.write_bytes(fetch(sized(r["image"], a.size)))
        return {"n": r["n"], "ko": r["ko"], "file": str(path.resolve()), "post": r["post"]}

    with ThreadPoolExecutor(8) as ex:
        for d in ex.map(download, res):
            print(json.dumps(d, ensure_ascii=False))
    print(f"credit: いらすとや (https://www.irasutoya.com/) / terms: {TERMS}", file=sys.stderr)


def cmd_labels(a, m):
    for l in m["labels"]:
        print(f"{l['ko']}\t{l['ja']}\t{l['en']}")


def main():
    p = argparse.ArgumentParser(description="Search irasutoya illustrations in Korean/English/Japanese")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("-l", "--limit", type=int, default=8)
    s.add_argument("--label", help="Korean label substring filter, e.g. 비즈니스")
    s.set_defaults(fn=cmd_search)

    g = sub.add_parser("get")
    g.add_argument("ids", type=int, nargs="+", help="n values from search")
    g.add_argument("--size", type=int, default=800, help="longest side px; 0 = original")
    g.add_argument("--out", default="irasutoya")
    g.set_defaults(fn=cmd_get)

    sub.add_parser("labels").set_defaults(fn=cmd_labels)

    a = p.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        a.fn(a, meta())
    except urllib.error.HTTPError as e:
        if e.code != 429:
            raise
        try:
            msg = json.loads(e.read())["message"]
        except Exception:
            msg = "Rate limit exceeded."
        print(f"rate limited (429): {msg} Retry-After: {e.headers.get('Retry-After', '?')}s", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
