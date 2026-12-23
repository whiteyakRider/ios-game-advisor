#!/usr/bin/env python3
"""列表查重与追加工具：读取 references/list-*.md 与可选会话状态文件。"""

import argparse
import json
import sys
from pathlib import Path

REFS = Path(__file__).resolve().parent.parent / "references"
LIST_FILES = {
    "collection": REFS / "list-collection.md",
    "excluded": REFS / "list-excluded.md",
    "recommended": REFS / "list-recommended.md",
}
CATEGORIES = ["休闲冒险", "休闲艺术", "生存制作", "故事冒险", "故事解谜", "策略"]


def parse_entries(path):
    """返回 [(行号, 条目名, 当前分类)]；跳过标题、引用与空行。"""
    entries = []
    category = None
    if not path.exists():
        return entries
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if line.startswith("## "):
            category = line[3:].strip()
            continue
        if not line or line.startswith("#") or line.startswith(">"):
            continue
        entries.append((lineno, line, category))
    return entries


def read_session(path):
    if not path:
        return []
    return [(i, line.strip(), "会话内已推荐") for i, line in enumerate(
        Path(path).read_text(encoding="utf-8").splitlines(), 1
    ) if line.strip() and not line.strip().startswith("#")]


def cmd_check(args):
    name = args.name.strip()
    sources = {k: parse_entries(v) for k, v in LIST_FILES.items()}
    if args.session_file:
        sources["session_recommended"] = read_session(args.session_file)
    exact = [k for k, items in sources.items() if any(n == name for _, n, _ in items)]
    case_insensitive = [k for k, items in sources.items()
                        if k not in exact and any(n.casefold() == name.casefold() for _, n, _ in items)]
    print(json.dumps({"name": name, "excluded_or_present": exact,
                      "case_variant_warning": case_insensitive,
                      "ok_to_recommend": not exact and not case_insensitive},
                     ensure_ascii=False, indent=2))


def append_line(path, name, after_category=None):
    text = path.read_text(encoding="utf-8") if path.exists() else "# 列表\n"
    if not text.endswith("\n"):
        text += "\n"
    if after_category:
        lines = text.splitlines()
        heading = f"## {after_category}"
        if heading not in lines:
            print(f"错误：未找到分类小节 {heading}", file=sys.stderr)
            sys.exit(1)
        insert_at = len(lines)
        for idx in range(lines.index(heading) + 1, len(lines)):
            if lines[idx].startswith("## "):
                insert_at = idx
                break
        while insert_at > 0 and not lines[insert_at - 1].strip():
            insert_at -= 1
        lines.insert(insert_at, name)
        text = "\n".join(lines) + "\n"
    else:
        # 插到末尾并移除结尾连续空行前的空白
        lines = text.rstrip("\n").splitlines()
        lines.append(name)
        text = "\n".join(lines) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def cmd_add(args):
    name = args.name.strip()
    target = args.session_file if (args.list == "recommended" and args.session_file) else LIST_FILES[args.list]
    existing = read_session(args.session_file) if (args.list == "recommended" and args.session_file) else parse_entries(target)
    if any(n == name for _, n, _ in existing):
        print(f"已存在，跳过：{name}")
        return
    if args.list == "collection" and not args.category:
        print("错误：添加到 collection 需指定 --category", file=sys.stderr)
        sys.exit(1)
    if args.category and args.category not in CATEGORIES:
        print(f"错误：未知分类 {args.category}", file=sys.stderr)
        sys.exit(1)
    append_line(Path(target), name, after_category=args.category if args.list == "collection" else None)
    print(f"已追加到 {target}：{name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_check = sub.add_parser("check", help="检查游戏是否已命中任一列表")
    p_check.add_argument("name")
    p_check.add_argument("--session-file", default=None)
    p_check.set_defaults(func=cmd_check)
    p_add = sub.add_parser("add", help="追加条目到指定列表")
    p_add.add_argument("--list", choices=list(LIST_FILES), required=True)
    p_add.add_argument("--name", required=True)
    p_add.add_argument("--category", choices=CATEGORIES, default=None)
    p_add.add_argument("--session-file", default=None)
    p_add.set_defaults(func=cmd_add)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
