---
name: irasutoya-ko
description: Find and insert いらすとや (irasutoya) illustrations using Korean, English, or Japanese natural-language queries via the unofficial Korean search service irasutoya.euiyun.com. Use when building slides, documents, blog posts, worksheets, or web pages that need friendly clip-art style illustrations, or when the user mentions 이라스토야, いらすとや, irasutoya, or asks for "귀여운 일러스트/삽화/클립아트".
---

# irasutoya-ko

Semantic search over ~25,000 いらすとや illustrations through https://irasutoya.euiyun.com (an unofficial external service, not affiliated with いらすとや). Queries work as full sentences in Korean, English, or Japanese; no keyword tuning is needed.

Requires Python 3 only (standard library).

## Commands

Script: `scripts/irasutoya.py` (relative to this skill directory)

```bash
python scripts/irasutoya.py search "회의하는 직장인"            # JSON lines: n, ko/ja/en titles, desc, labels, post, thumb, score
python scripts/irasutoya.py search "사과" --label 과일 -l 5     # filter by Korean label substring
python scripts/irasutoya.py get 7840 2740 --out ./img           # download PNGs from the official Blogger CDN
python scripts/irasutoya.py get 7840 --size 320                 # 800 default (slides), 320 icons, 0 original
python scripts/irasutoya.py labels                              # all labels: ko / ja / en
```

## Workflow

1. Run `search` with the concept the document needs, phrased naturally. Try 2-3 phrasings for important images and compare.
2. Pick by `ko`/`desc` and `labels`, not by score alone. Keep one visual style per document by preferring items that share a label.
3. Run `get` only for the items you will actually use, then reference the local files.
4. Claude artifacts / Claude Design block external image hosts via CSP: use the downloaded files (upload them as artifact assets) instead of hotlinking.
5. Posts with `imgCount > 1` have variations; only the first image is fetched. Link the `post` URL if the user wants the others.

## Usage limits

The service is free and runs on a limited budget. Per IP: 30 API requests per minute and 1000 per day (resets at 00:00 KST). Each `search` costs 2 requests and each `get` costs 1; image downloads themselves are not counted.

- Search only as much as the document needs. Do not loop over large keyword lists or bulk-crawl the catalog.
- On exit code 2 (`rate limited (429)`), do not retry in a loop. For the per-minute limit, wait about a minute once; for the daily limit, stop and tell the user to try again tomorrow, then continue the task without new illustrations.

## Rules

- Always include a credit line such as "イラスト: いらすとや" near the images or in the document footer, and mention the terms: https://www.irasutoya.com/p/terms.html
- いらすとや terms: free for personal and commercial use, but using 21 or more illustrations in a single commercial work requires a paid license. If the work looks commercial (client deliverable, product, ads, paid content), count illustrations used; when it would reach 21, tell the user once and let them decide.
- Do not redistribute the images as a collection or re-host them as standalone assets; use them embedded in the user's work.
- Do not claim the images or this service are official いらすとや products.
