#!/usr/bin/env python3
"""Generate the Markdown navigation from the repository's content directories."""

import argparse
from pathlib import Path
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
DATE_PREFIX = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:_|$)")
DATE_FIELD = re.compile(
    r"^\s*(?:[-*>]\s*)?(?:\*\*)?(?:发布日期|发布时间|整理日期|日期)"
    r"(?:\*\*)?\s*[：:]\s*(?:\*\*)?(\d{4}-\d{2}-\d{2})",
    re.MULTILINE,
)
HEADING = re.compile(r"^#\s+(.+)$", re.MULTILINE)

# The remaining research directories and standalone reports appear on the home page.
CATEGORIES = [
    ("research/ai-tech", "AI 技术研究", "AI Agent、大模型、知识库与工程实践", "ai-tech_index.md"),
    ("research/business", "工作业务研究", "Android 架构、工作实践与商业研究", "business_index.md"),
    ("research/finance", "投资研究", "资产配置、标的跟踪与分析报告", "finance_index.md"),
    ("research/social", "社会话题", "社会现象与热点", None),
    ("ai-tech", "AI 技术专题", "独立 AI 技术专题", None),
    ("vehicle-tech", "车载技术", "汽车电子与车机技术", None),
    ("life", "每日治愈", "生活记录", None),
]

FINANCE_SECTIONS = {
    "active": "正在投资",
    "long-term": "长期持有",
    "trend": "跟随趋势",
}

INDEX_FILES = {ROOT / "INDEX.md"}
INDEX_FILES.update(
    ROOT / directory / index
    for directory, _, _, index in CATEGORIES
    if index
)


def documents(directory):
    return {
        path for path in directory.rglob("*.md")
        if path.is_file() and path not in INDEX_FILES
    }


def metadata(path):
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    heading = HEADING.search(text)
    title = heading.group(1).strip() if heading else path.stem
    # Remove Markdown inline markers from headings to keep table links readable.
    title = re.sub(r"[\[\]`*]", "", title)
    title = title.replace("|", "｜")
    date_match = DATE_PREFIX.match(path.stem) or DATE_FIELD.search(
        "\n".join(text.splitlines()[:30])
    )
    return (date_match.group(1) if date_match else "", title)


def markdown_link(path, base, title):
    relative = path.relative_to(base).as_posix()
    return f"[{title}]({quote(relative, safe='/')})"


def sorted_documents(paths, details):
    return sorted(paths, key=lambda path: (details[path][0], path.as_posix()), reverse=True)


def date_table(paths, base, details):
    lines = ["| 日期 | 文档 |", "| --- | --- |"]
    for path in sorted_documents(paths, details):
        date, title = details[path]
        lines.append(f"| {date or '—'} | {markdown_link(path, base, title)} |")
    return lines


def category_index(title, description, directory, paths, details):
    lines = [
        f"# {title}索引",
        "",
        description,
        "",
        f"共 {len(paths)} 篇文档，按日期倒序排列。",
        "",
        "[返回总索引](../../INDEX.md)",
        "",
    ]
    if directory == ROOT / "research/finance":
        general = {
            path for path in paths
            if path.relative_to(directory).parts[0] not in FINANCE_SECTIONS
        }
        sections = [("综合投资研究", general)]
        sections.extend(
            (name, {path for path in paths if path.is_relative_to(directory / folder)})
            for folder, name in FINANCE_SECTIONS.items()
        )
        for name, subset in sections:
            lines.extend([f"## {name}（{len(subset)} 篇）", "", *date_table(subset, directory, details), ""])
    else:
        lines.extend(date_table(paths, directory, details))
    return "\n".join(lines).rstrip() + "\n"


def build_indexes():
    groups = []
    assigned = set()
    for directory, title, description, index in CATEGORIES:
        base = ROOT / directory
        paths = documents(base)
        assert not assigned.intersection(paths), f"Overlapping categories: {directory}"
        assigned.update(paths)
        groups.append((base, title, description, index, paths))

    other = documents(ROOT / "research") - assigned
    groups.append((ROOT / "research", "独立及其他研究", "跨领域研究报告", None, other))
    assigned.update(other)

    details = {path: metadata(path) for path in assigned}
    output = {}
    home = [
        "# Research Studio 文档索引",
        "",
        f"共收录 {len(assigned)} 篇文档。新增文章后运行 `python3 scripts/update_indexes.py` 同步索引。",
        "",
        "## 分类导航",
        "",
        "| 分类 | 文档数 | 内容 |",
        "| --- | ---: | --- |",
    ]
    for base, title, description, index, paths in groups:
        destination = (
            markdown_link(base / index, ROOT, title)
            if index else f"[{title}](#{title.lower().replace(' ', '-')})"
        )
        home.append(f"| {destination} | {len(paths)} | {description} |")
        if index:
            output[base / index] = category_index(title, description, base, paths, details)

    latest = [path for path in sorted_documents(assigned, details) if details[path][0]][:12]
    home.extend(["", "## 最新文章", "", "| 日期 | 文档 | 分类 |", "| --- | --- | --- |"])
    group_names = {
        path: title for _, title, _, _, paths in groups for path in paths
    }
    for path in latest:
        date, title = details[path]
        home.append(f"| {date} | {markdown_link(path, ROOT, title)} | {group_names[path]} |")

    for _, title, _, index, paths in groups:
        if not index:
            home.extend(["", f"## {title}", "", *date_table(paths, ROOT, details)])
    output[ROOT / "INDEX.md"] = "\n".join(home).rstrip() + "\n"
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated indexes differ from disk.")
    args = parser.parse_args()
    stale = []
    for path, content in build_indexes().items():
        previous = path.read_text(encoding="utf-8") if path.exists() else None
        if content == previous:
            continue
        stale.append(path.relative_to(ROOT))
        if not args.check:
            path.write_text(content, encoding="utf-8")
    if stale:
        action = "Outdated" if args.check else "Updated"
        for path in stale:
            print(f"{action}: {path}")
    else:
        print("All indexes are current.")
    return int(args.check and bool(stale))


if __name__ == "__main__":
    raise SystemExit(main())
