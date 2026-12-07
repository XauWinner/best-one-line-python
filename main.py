"""Best One Line of Python: a one-line JWT payload decoder.

The entry line, pasted as plain text, decodes the payload of any JSON Web
Token and prints it as a Python dict. Its edge is density and craft: a
walrus capture plus exact base64url padding arithmetic,
"'=' * (-len(s) % 4)", which adds exactly the padding the payload needs
(0, 1 or 2 chars) — no more, no less.
"""
import ast
import os
import sys

LINE = "import json,base64;print(json.loads(base64.urlsafe_b64decode((s:=input().split('.')[1])+'='*(-len(s)%4))))"


def main():
    # Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 500
    # characters, not only white space. Enforce before writing anything.
    if not (1 <= len(LINE) <= 500):
        print(f"gate: entry is {len(LINE)} characters, must be 1-500", file=sys.stderr)
        sys.exit(1)
    if "\n" in LINE or "\r" in LINE:
        print("gate: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if not LINE.strip():
        print("gate: entry must not be only white space", file=sys.stderr)
        sys.exit(1)
    LINE.encode("utf-8")
    try:
        ast.parse(LINE)
    except SyntaxError as exc:
        print(f"gate: entry is not valid Python: {exc}", file=sys.stderr)
        sys.exit(1)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
