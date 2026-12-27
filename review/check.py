#!/usr/bin/env python3
"""檢查一部經的譯文修改有沒有超出審查規則。

用法（在 repo 根目錄）：
  python3 review/check.py diamond [比較基準，預設 origin/main]              經意
  python3 review/check.py diamond-readability [比較基準，預設 origin/main]  易讀性
只讀不寫。會檢查還沒 commit 的修改。
"""
import json
import re
import subprocess
import sys

SUTRAS = ["diamond", "perfect-enlightenment", "vimalakirti",
          "six-paramitas", "lankavatara", "shurangama"]
ACCURACY = "\n# 四、審查結果\n"
READABILITY = "\n# 五、易讀性校對結果\n"
SUFFIX = "-readability"


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], check=True,
                          capture_output=True, encoding="utf-8").stdout


def dump(rows):
    return "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n"


def parts(text):
    """把審查包拆成：審查包本文、四（經意結果）、五（易讀性結果）。"""
    text, _, readability = text.partition(READABILITY)
    body, mark, accuracy = text.partition(ACCURACY)
    return body.rstrip(), (mark + accuracy).strip(), readability.strip()


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    readability = arg.endswith(SUFFIX)
    name = arg[:-len(SUFFIX)] if readability else arg
    if name not in SUTRAS:
        sys.exit("用法：python3 review/check.py <" + "|".join(SUTRAS) + ">[" + SUFFIX + "] [比較基準]")
    base = git("merge-base", sys.argv[2] if len(sys.argv) > 2 else "origin/main", "HEAD").strip()
    errors, notes, changed = [], [], []

    for line in git("log", "--no-merges", "--format=%h %ae %ce", f"{base}..HEAD").splitlines():
        commit, *mails = line.split(" ")
        if not all(m.endswith("@users.noreply.github.com") or m == "noreply@github.com" for m in mails):
            errors.append(f"commit {commit}：信箱不是 GitHub 的 noreply 地址，先改好再推")

    files = set(git("diff", "--name-only", "--no-renames", base).split("\n"))
    files |= set(git("ls-files", "--others", "--exclude-standard").split("\n"))
    files.discard("")
    allowed = re.compile(rf"{re.escape(name)}/juan\d\d\.json|review/{re.escape(name)}\.md")
    errors += [f"不該動到的檔案：{f}" for f in sorted(files) if not allowed.fullmatch(f)]

    pack = f"review/{name}.md"
    if pack in files:
        old = parts(git("show", f"{base}:{pack}"))
        try:
            new = parts(open(pack, encoding="utf-8").read())
        except FileNotFoundError:
            new = ("", "", "")
        if readability and old[:2] != new[:2]:
            errors.append(f"{pack}：易讀性校對只能填最後的「五、易讀性校對結果」")
        if not readability and ((old[0], old[2]) != (new[0], new[2]) or not new[1]):
            errors.append(f"{pack}：只能改「四、審查結果」")
    settled = set(re.findall(r"^\| *(\d\d-\d\d\d) *\|", parts(git("show", f"{base}:{pack}"))[1], re.M))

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
            if a["t"].count("有一次") > b["t"].count("有一次"):
                notes.append(f"{i}：少了「有一次」。經首的「一時」固定譯「有一次」")
            if readability and i in settled:
                notes.append(f"{i}：經意審查提過這一段，要對審 AI 和校訂 AI 都同意才能改")
            if readability and b["t"].count("（") > a["t"].count("（"):
                notes.append(f"{i}：（）變多了，確認沒有加進新的解釋")

    for a, b in changed:
        print(f"### {a['id']}\n原譯：{a['t']}\n\n新譯：{b['t']}\n")
    print(f"改了 {len(changed)} 段。")
    if notes:
        print("\n請留意（不算錯誤）：")
        print("\n".join("- " + n for n in notes))
    if errors:
        print("\n有問題，請先修正：")
        print("\n".join("- " + e for e in errors))
        sys.exit(1)
    print("檢查通過（只檢查格式和範圍，不代表譯文正確）。")


if __name__ == "__main__":
    main()
