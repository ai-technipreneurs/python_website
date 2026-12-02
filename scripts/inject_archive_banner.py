"""Inject an archive banner into the top of every notebook in the legacy site.

One-shot before archiving `ai-technipreneurs/python_website`. The banner points
visitors to the successor site. Safe to re-run (idempotent via marker string).
"""
import json
import pathlib
import sys

MARKER = "pyproscidas-archive-banner-v1"
NEW_URL = "https://airina-labs.github.io/python-for-science/"
ARCHIVE_DATE = "2026-12-02"

BANNER_SOURCE = f"""<!-- {MARKER} -->
<div style="
  background: linear-gradient(135deg, #fff7ed 0%, #fef3c7 100%);
  border: 1px solid #f59e0b;
  border-left: 5px solid #d97706;
  border-radius: 10px;
  padding: 14px 20px;
  margin: 0 0 18px;
  font-family: -apple-system, 'Segoe UI', sans-serif;
  color: #78350f;
  line-height: 1.5;
">
<div style="font-weight:600; font-size:0.95em; margin-bottom:4px;">
&#9888;&#65039; Archived site — no longer maintained ({ARCHIVE_DATE})
</div>
<div style="font-size:0.9em;">
The course has moved to a new home:
<a href="{NEW_URL}" style="color:#9a3412; font-weight:600; text-decoration:underline;">{NEW_URL}</a>.
This page remains online so existing links keep working, but new content and fixes land on the new site.
</div>
</div>
"""


def already_banned(cells) -> bool:
    return any(
        MARKER in ("".join(c["source"]) if isinstance(c.get("source"), list) else c.get("source", ""))
        for c in cells
    )


def inject(nb_path: pathlib.Path) -> bool:
    data = json.loads(nb_path.read_text(encoding="utf-8"))
    if already_banned(data["cells"]):
        return False
    banner_cell = {
        "cell_type": "markdown",
        "metadata": {"tags": ["archive-banner"]},
        "source": BANNER_SOURCE.splitlines(keepends=True),
    }
    data["cells"].insert(0, banner_cell)
    nb_path.write_text(
        json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return True


def main() -> None:
    root = pathlib.Path(__file__).resolve().parent.parent
    targets = []
    for sub in ("notebooks", "labs", "practicals", "challenges"):
        targets.extend((root / sub).glob("*.ipynb"))
    touched = 0
    for nb in sorted(targets):
        if inject(nb):
            print(f"banner: {nb.relative_to(root)}")
            touched += 1
        else:
            print(f"skip   : {nb.relative_to(root)} (already banned)")
    print(f"done — {touched} notebooks banned, {len(targets)-touched} already had the marker")


if __name__ == "__main__":
    main()
