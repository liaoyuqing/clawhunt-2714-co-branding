# -*- coding: utf-8 -*-
"""按可见图形面积复算 18 个占位标志的视觉等高系数。

  python tools/visual_height.py          # 打印实测表
  python tools/visual_height.py --check  # 与 data/visual-height-report.json 比对，不一致则退出码 1
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import spec_lib as S

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOLERANCE = 0.005


def recompute():
    spec = S.load_spec()
    logos = S.load_logos()
    return S.normalize_visual_height(logos["logos"], logos["platform"], spec)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    rep = recompute()
    H = rep["targetHeightPx"]
    print("目标高度 H = %dpx · 基准面积 A平台 = %.1f · 目标密度 %.2f · 限幅 %.2f–%.2f"
          % (H, rep["platformInkAreaAt64"], rep["targetDensity"], rep["clamp"][0], rep["clamp"][1]))
    print("%-3s %-10s %-10s %8s %8s %8s %6s" % ("#", "中文名称", "图形", "rho", "s", "h(px)", "限幅"))
    for i, r in enumerate(rep["rows"], start=1):
        print("%-3d %-10s %-10s %8.3f %8.3f %8.2f %6s"
              % (i, r["name"], r["shape"], r["density"], r["scale"], r["displayHeight"],
                 "是" if r["clamped"] else "否"))

    path = DATA / "visual-height-report.json"
    if not path.exists():
        print("缺少 %s，请先运行 python tools/build.py" % path.name)
        return 1
    stored = json.loads(path.read_text(encoding="utf-8"))
    bad = []
    if len(stored.get("rows", [])) != len(rep["rows"]):
        bad.append("行数不一致")
    for a, b in zip(stored["rows"], rep["rows"]):
        if abs(a["scale"] - b["scale"]) > TOLERANCE or a["clamped"] != b["clamped"]:
            bad.append("%s: 存储 s=%.4f / 复算 s=%.4f" % (b["id"], a["scale"], b["scale"]))
    if bad:
        print("复算不一致（%d 项）：" % len(bad))
        for b in bad:
            print("  -", b)
        return 1
    print("复算一致：%d 行，容差 %.3f；触限幅 %d 个"
          % (len(rep["rows"]), TOLERANCE, sum(1 for r in rep["rows"] if r["clamped"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
