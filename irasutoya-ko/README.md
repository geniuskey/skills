# irasutoya-ko

An agent skill that finds いらすとや (irasutoya) illustrations from natural-language queries in Korean, English, or Japanese, and downloads them for use in slides, documents, blog posts, worksheets, and web pages.

It uses [irasutoya.euiyun.com](https://irasutoya.euiyun.com), an unofficial semantic search service over ~25,000 illustrations. Neither this skill nor the service is affiliated with いらすとや.

## Install

```bash
npx skills add geniuskey/skills --skill irasutoya-ko
```

It asks which agents to install to and whether to install for the current project or globally. To skip the prompts:

```bash
npx skills add geniuskey/skills --skill irasutoya-ko --agent claude-code -g -y
```

### Manual install

Copy the whole `irasutoya-ko/` folder into your agent's skills directory.

```bash
git clone https://github.com/geniuskey/skills.git
cp -r skills/irasutoya-ko ~/.claude/skills/          # Claude Code (global)
cp -r skills/irasutoya-ko .claude/skills/            # Claude Code (project)
```

```powershell
git clone https://github.com/geniuskey/skills.git
Copy-Item -Recurse skills\irasutoya-ko $env:USERPROFILE\.claude\skills\
```

Other agents: use `.roo/skills/` (Roo Code) or `~/.config/opencode/skills/` (OpenCode). OpenCode also reads `~/.claude/skills/`.

Requires Python 3 (standard library only).

## Usage

Ask your agent for illustrations in plain language, for example:

- "Make a slide deck about office meetings with irasutoya illustrations"
- "이라스토야 일러스트로 안전교육 자료 만들어줘"
- "Find a cute illustration of a cat working on a laptop"

The agent runs the bundled CLI:

```bash
python scripts/irasutoya.py search "people having a meeting at the office"
python scripts/irasutoya.py search "사과" --label 과일 -l 5
python scripts/irasutoya.py get 2586 18729 --out ./img
python scripts/irasutoya.py get 2586 --size 320
python scripts/irasutoya.py labels
```

| Command | Description |
|---------|-------------|
| `search <query>` | Semantic search. Prints JSON lines with titles (ko/ja/en), description, labels, post URL, thumbnail, and score. `--label` filters by label, `-l` sets the limit. |
| `get <n>...` | Downloads PNGs from the official Blogger CDN. `--size` 800 (default), 320, or 0 (original). |
| `labels` | Lists all labels in Korean, Japanese, and English. |

## Usage limits

The API is rate limited per IP: 30 requests per minute and 1000 per day (resets at 00:00 KST). Each `search` uses 2 requests and each `get` uses 1. When a limit is hit, the script exits with code 2 and prints the reason and `Retry-After` seconds.

## Terms of use

Illustrations belong to いらすとや. Follow the [official terms](https://www.irasutoya.com/p/terms.html):

- Free for personal and commercial use, with a credit line such as "イラスト: いらすとや".
- Using 21 or more illustrations in a single commercial work requires a paid license.
- Do not redistribute the images as a collection or re-host them as standalone assets.

The skill instructs the agent to add credits and warn before the 21-illustration limit.
