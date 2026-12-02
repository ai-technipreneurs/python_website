# python_website — archived

> ⚠️ **This repository is archived as of 2026-12-02 and no longer maintained.**
>
> The course has moved to a new home:
> **<https://airina-labs.github.io/python-for-science/>**
> (source: [`AIRINA-Labs/python-for-science`](https://github.com/AIRINA-Labs/python-for-science))
>
> The frozen Jupyter Book v1 build of this site remains deployed at
> <https://ai-technipreneurs.github.io/python_website/> so existing links keep
> working, but all new content, fixes, and curriculum changes land on the new
> Quarto-based successor.

---

## What this was

An 18-lecture Jupyter Book introduction to Python for Scientific Computing &
Data Science (PyPro-SCiDaS), by **Yaé Ulrich Gaba**. First deployed July 2026,
frozen December 2026.

## Why we moved

- The pipeline that synced lecture sources into this repo via a rewrite script
  was fragile (five documented gotchas, mostly URL rewrites and image mirrors).
- Jupyter Book v1 is end-of-life — `jupyter-book<2` had to be pinned permanently
  to keep the build working.
- Quarto renders `.ipynb` natively, removes the sync pipeline entirely, and
  ships modern defaults (dark mode, search, OG cards, better typography).

The successor repo preserves the same 18 lectures and the three graded
challenges, drops the legacy practicals, and ships a fresh editorial design.
