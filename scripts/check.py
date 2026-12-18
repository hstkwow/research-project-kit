#!/usr/bin/env python3
"""检查课题框架是否完整、有没有过时. 只读, 不改任何文件.
用法: check.py <项目目录>    有必须处理的问题时退出码为 1
"""
import datetime
import re
import sys
import unicodedata
from pathlib import Path

DOCS = ["CLAUDE.md", "handoff.md", "brainstorm.md", "papers/README.md", "papers/摘要.md",
        "experiment/README.md", "experiment/results/results.md"]
nfc = lambda s: unicodedata.normalize("NFC", s)  # macOS 文件名可能是分解形式, 统一后再比


def check(root):
    bad, warn = [], []
    texts = {}
    for d in DOCS:
        p = root / d
        if p.is_file():
            texts[d] = nfc(p.read_text(encoding="utf-8"))
        else:
            bad.append(f"缺文件: {d}")

    for d, t in texts.items():
        n = len(re.findall(r"\{\{.+?\}\}", t))
        if n:
            warn.append(f"{d} 还有 {n} 处 {{{{…}}}} 没填")
        for link in re.findall(r"\]\(<?([^)>#]+)[^)]*\)", t):
            if not re.match(r"[a-z]+:", link) and not (root / d).parent.joinpath(link).exists():
                bad.append(f"{d} 里的链接失效: {link}")

    if len(texts.get("CLAUDE.md", "")) > 8000:
        warn.append("CLAUDE.md 超过 8000 字, 每次都会整份读入, 建议把细节移到别的文档")

    papers = root / "papers"
    if papers.is_dir():
        index, notes = texts.get("papers/README.md", ""), texts.get("papers/摘要.md", "")
        pdfs = sorted(nfc(p.stem) for p in papers.glob("*.pdf"))
        missing = [p for p in pdfs if p not in index]
        if missing:
            bad.append(f"{len(missing)} 篇论文没登记: " + ", ".join(missing[:5]))
        unread = [p for p in pdfs if p not in notes]
        if unread:
            warn.append(f"{len(unread)} / {len(pdfs)} 篇论文没有摘要")
        dirs = [p.name for p in papers.iterdir() if p.is_dir() and not p.name.startswith(".")]
        if dirs:
            warn.append("papers/ 里有文件夹: " + ", ".join(sorted(dirs)))

    m = re.search(r"最后更新[:：]\s*(\d{4})-(\d{1,2})-(\d{1,2})", texts.get("handoff.md", ""))
    if m:
        try:
            days = (datetime.date.today() - datetime.date(*map(int, m.groups()))).days
            if days > 14:
                warn.append(f"handoff.md 已经 {days} 天没更新")
        except ValueError:
            bad.append("handoff.md 的日期写错了")
    elif "handoff.md" in texts:
        warn.append("handoff.md 没写最后更新日期 (格式 2026-01-31)")
    return bad, warn


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit("用法: check.py <项目目录>")
    bad, warn = check(Path(sys.argv[1]))
    for b in bad:
        print("[必须处理]", b)
    for w in warn:
        print("[建议]", w)
    if not bad and not warn:
        print("没有发现问题")
    sys.exit(bool(bad))
