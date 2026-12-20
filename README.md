# Skills

Claude Code skills collection.

소개 페이지: https://pages.euiyun.com/skills/

## Skills

| Skill | Description |
|-------|-------------|
| [irasutoya-ko](./irasutoya-ko/) | Find and download いらすとや illustrations with Korean, English, or Japanese natural-language queries |

## Install

[`skills`](https://github.com/vercel-labs/skills) CLI로 설치합니다. 설치할 에이전트와 범위(프로젝트/전역)를 물어봅니다.

```bash
npx skills add geniuskey/skills --skill irasutoya-ko

# 질문 없이 Claude Code 전역에 설치
npx skills add geniuskey/skills --skill irasutoya-ko --agent claude-code -g -y
```

### 수동 설치

저장소를 클론한 뒤 스킬 폴더 전체를 에이전트의 스킬 디렉터리로 복사합니다.

```bash
git clone https://github.com/geniuskey/skills.git
cp -r skills/irasutoya-ko ~/.claude/skills/          # Claude Code (전역)
cp -r skills/irasutoya-ko .claude/skills/            # Claude Code (프로젝트)
```

```powershell
git clone https://github.com/geniuskey/skills.git
Copy-Item -Recurse skills\irasutoya-ko $env:USERPROFILE\.claude\skills\
```

| 에이전트 | 프로젝트 | 전역 |
|---------|---------|------|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Roo Code | `.roo/skills/` | `~/.roo/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |

> OpenCode는 `~/.claude/skills/` 경로도 인식합니다.

## License

MIT
