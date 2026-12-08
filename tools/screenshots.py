# -*- coding: utf-8 -*-
"""把规范页与规范图另存为 PNG，便于在浏览器/聊天里直接预览。

  python tools/screenshots.py
"""
from __future__ import annotations

from pathlib import Path

import spec_lib as S
import layout as L
from layout import PW, PH
import pages_lockups as P1
import pages_system as P2
import pages_walls as P3
import pages_ref as P4
from build import page_chrome

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "spec" / "screenshots"

PAGES = [
    ("p01", "封面", P1.page_cover),
    ("p02", "横向并列 / 上下排列", P1.page_lockups_ab),
    ("p03", "× 联名 / 主办协办支持", P1.page_lockups_cd),
    ("p04", "视觉等高五步", P2.page_visual_height),
    ("p05", "间距与分隔线", P2.page_spacing),
    ("p06", "标志墙 3 / 6", P3.page_wall_3_6),
    ("p07", "标志墙 12 / 24", P3.page_wall_12_24),
    ("p08", "替换前后对照", P3.page_replace_demo),
    ("p09", "不规范标志处理", P4.page_noncompliant),
    ("p10", "占位标志清单", P4.page_inventory),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ctx = L.Ctx()
    n = 0
    for i, (pid, title, fn) in enumerate(PAGES, start=1):
        body = fn(ctx)
        if i > 1:
            body = page_chrome(ctx, i, len(PAGES), title) + body
        img = S.render_prims(body, PW, PH, "#FFFFFF", scale=1.5)
        p = OUT / ("%s-%s.png" % (pid, title.replace(" / ", "-").replace(" ", "")))
        img.save(p)
        n += 1
    pairs = {
        "wall-3-before": ["l09", "l10", "l11"],
        "wall-3-after": ["l12", "l13", "l14"],
        "wall-12-before": [lg["id"] for lg in ctx.logos["logos"]][:12],
        "wall-12-after": [lg["id"] for lg in ctx.logos["logos"]][6:18],
    }
    for name, ids in pairs.items():
        prims, W, H, w = L.fig_wall(ctx, 3 if "3" in name else 12, 4, 4, ids=ids)
        img = S.render_prims(prims, W + 8, H + 8, "#FFFFFF", scale=2)
        img.save(OUT / (name + ".png"))
        n += 1
    print("截图 %d 张 → %s" % (n, OUT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
