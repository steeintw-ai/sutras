#!/usr/bin/env python3
"""檢查一部經的譯文修改有沒有超出審查規則。

用法（在 repo 根目錄）：python3 review/check.py diamond [比較基準，預設 origin/main]
只讀不寫。會檢查還沒 commit 的修改。
"""
import json
import re
import subprocess
import sys

SUTRAS = ["diamond", "perfect-enlightenment", "vimalakirti",
          "six-paramitas", "lankavatara", "shurangama"]


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], check=True,
                          capture_output=True, encoding="utf-8").stdout


def dump(rows):
    return "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n"


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in SUTRAS:
        sys.exit("用法：python3 review/check.py <" + "|".join(SUTRAS) + "> [比較基準]")
    name = sys.argv[1]
    base = git("merge-base", sys.argv[2] if len(sys.argv) > 2 else "origin/main", "HEAD").strip()
    errors, changed = [], []

    files = set(git("diff", "--name-only", "--no-renames", base).split("\n"))
    files |= set(git("ls-files", "--others", "--exclude-standard").split("\n"))
    files.discard("")
    allowed = re.compile(rf"{re.escape(name)}/juan\d\d\.json|review/{re.escape(name)}\.md")
    errors += [f"不該動到的檔案：{f}" for f in sorted(files) if not allowed.fullmatch(f)]

    pack = f"review/{name}.md"
    if pack in files:
        mark = "\n# 四、審查結果\n"
        old = git("show", f"{base}:{pack}")
        try:
            new = open(pack, encoding="utf-8").read()
        except FileNotFoundError:
            new = ""
        if mark not in new or old.split(mark)[0] != new.split(mark)[0]:
            errors.append(f"{pack}：只能改最後的「四、審查結果」")

    for path in git("ls-tree", "--name-only", base, f"{name}/").split("\n"):
        if not re.fullmatch(r".*/juan\d\d\.json", path):
            continue
        old = json.loads(git("show", f"{base}:{path}"))
        try:
            raw = open(path, encoding="utf-8", newline="").read()
            new = json.loads(raw)
        except (OSError, ValueError) as e:
            errors.append(f"{path}：讀不到或不是正確的 JSON（{e}）")
            continue
        if not isinstance(new, list) or [r.get("id") if isinstance(r, dict) else None for r in new] != [r["id"] for r in old]:
            errors.append(f"{path}：段落數、編號或順序和原本不同")
            continue
        if raw != dump(new):
            errors.append(f"{path}：排版要維持一段一行（欄位順序 id、k、s、t）")
        for a, b in zip(old, new):
            i = a["id"]
            if set(b) != set(a) or a["k"] != b["k"] or a["s"] != b["s"]:
                errors.append(f"{i}：只能改 t，其他欄位要和原本相同")
                continue
            if a["t"] == b["t"]:
                continue
            changed.append((a, b))
            if not isinstance(b["t"], str) or not b["t"].strip():
                errors.append(f"{i}：白話是空的")
                continue
            if a["k"] == "p:dharani":
                errors.append(f"{i}：咒語段落不要改")
            if a["k"] == "lg" and b["t"].count("\n") != a["t"].count("\n"):
                errors.append(f"{i}：偈頌的行數和原本不同")

    for a, b in changed:
        print(f"### {a['id']}\n原譯：{a['t']}\n\n新譯：{b['t']}\n")
    print(f"改了 {len(changed)} 段。")
    if errors:
        print("\n有問題，請先修正：")
        print("\n".join("- " + e for e in errors))
        sys.exit(1)
    print("檢查通過（只檢查格式和範圍，不代表譯文正確）。")


if __name__ == "__main__":
    main()
