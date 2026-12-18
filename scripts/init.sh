#!/bin/bash
# 建科研课题的骨架。用法: init.sh <项目目录>
# 已存在的文件一律不覆盖, 可以重复运行.
set -euo pipefail
if [ $# -ne 1 ]; then echo "用法: init.sh <项目目录>" >&2; exit 1; fi
TPL="$(cd "$(dirname "${BASH_SOURCE[0]}")/../templates" && pwd)"
mkdir -p -- "$1"; cd -- "$1"
mkdir -p code doc papers experiment/results

put() {
    if [ -e "$2" ] || [ -L "$2" ]; then echo "  跳过 $2 (已存在)"
    else cp "$TPL/$1" "$2"; echo "  新建 $2"; fi
}
put CLAUDE.md     CLAUDE.md
put AGENTS.md     AGENTS.md
put handoff.md    handoff.md
put brainstorm.md brainstorm.md
put papers.md     papers/README.md
put summaries.md  papers/摘要.md
put experiment.md experiment/README.md
put results.md    experiment/results/results.md
put gitignore     .gitignore
echo "骨架在 $(pwd)。接下来把 {{…}} 换成实际内容, 再运行 check.py。"
