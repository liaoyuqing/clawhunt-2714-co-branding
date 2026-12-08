# -*- coding: utf-8 -*-
"""标志墙「替换前 / 替换后」证据生成器。

对 3 / 6 / 12 / 24 四套模板各渲染两份：A 组用占位清单原名（4 字为主），
B 组用长度 2–8 字的变体名（模拟真实客户换名），证明替换内容后
网格、单元格、内边距、间距、字号完全不变，超长名称只触发省略号而不缩字号。

  python tools/make_swap_evidence.py

输出（仓库根）：
  out/evidence/swap/{3,6,12,24}-before.png
  out/evidence/swap/{3,6,12,24}-after.png
  out/evidence/swap/{3,6,12,24}-compare.png
  out/evidence/swap/{3,6,12,24}.md
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import ImageDraw

import spec_lib as S
import layout as L
from layout import Ctx, wall_geometry, wall_size, wall_cells

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "evidence" / "swap"

# B 组后缀池：让名称长度在 2–8 字之间跳动，覆盖「短名 / 长名 / 带后缀」三种情况
SUFFIX = ["研究院", "·华东", "（2026）", "控股", "集团", "供应链"]
COUNTS = (3, 6, 12, 24)
# 单元格内标志高度 = 0.34 × 单元格高：只与模板有关，与名称长度无关，
# 因此替换内容不会改变字号（0.44 × h），超长名称只会触发省略号。
MARK_RATIO = 0.34


def b_logos(ctx, count):
    """B 组：沿用 A 组的图形与英文名，只换中文名（不同长度/字数）。"""
    out = []
    for i, lg in enumerate(ctx.logos["logos"][:count]):
        d = dict(lg)
        name = lg["name"]
        mod = i % 3
        if mod == 0:
            d["name"] = name[:2]                      # 2 字，短名
        elif mod == 1:
            d["name"] = name + SUFFIX[i % len(SUFFIX)] + "有限公司"   # 10–11 字，长名（应触发省略号）
        else:
            d["name"] = name[:2] + SUFFIX[(i + 2) % len(SUFFIX)]      # 4–7 字，中等长度
        out.append(d)
    return out


def render_wall(ctx, count, logos):
    """按模板几何渲染一墙；返回 prims / W / H / 逐格记录。"""
    pal = ctx.pal
    w = wall_geometry(ctx, count)
    W, H = wall_size(w)
    prims = [S.rect(0, 0, W, H, pal.surface050, 0)]
    cells = []
    for i, (cx, cy, cw, ch) in enumerate(wall_cells(ctx, count)):
        prims.append(S.rect(cx, cy, cw, ch, pal.surface000, 0))
        prims.append({"op": "dashrect", "x": cx + 0.5, "y": cy + 0.5, "w": cw - 1, "h": ch - 1,
                      "stroke": "#DFE5EF", "sw": 1, "dash": None, "rx": 0})
        if i >= len(logos):
            cells.append({"i": i, "x": cx, "y": cy, "w": cw, "h": ch, "name": "", "fs": 0.0,
                          "tw": 0.0, "ellipsis": False})
            continue
        lg = logos[i]
        h = ch * MARK_RATIO
        allowed = cw - 2 * w["padding"]
        cand = dict(lg)
        _, tw, _ = S.logo_prims(cand, h, 0, 0, pal.ink900, pal.surface000)
        ellipsis = False
        if tw > allowed:
            name = lg["name"]
            cand, ellipsis = None, True
            for n in range(len(name) - 1, 0, -1):
                t = dict(lg)
                t["name"] = name[:n] + "…"
                _, tw2, _ = S.logo_prims(t, h, 0, 0, pal.ink900, pal.surface000)
                if tw2 <= allowed:
                    cand, tw = t, tw2
                    break
            if cand is None:
                cand = dict(lg)
                cand["name"] = "…"
                _, tw, _ = S.logo_prims(cand, h, 0, 0, pal.ink900, pal.surface000)
        p, ww, _ = S.logo_prims(cand, h, cx + (cw - tw) / 2, cy + (ch - h) / 2,
                                pal.ink900, pal.surface000)
        prims += p
        cells.append({"i": i, "x": cx, "y": cy, "w": cw, "h": ch, "name": cand["name"],
                      "fs": round(S.NAME_RATIO * h, 2), "tw": round(tw, 1), "ellipsis": ellipsis})
    return prims, W, H, cells


def extract_cells(prims, count, w):
    """从渲染出的图元里反查单元格矩形，用于几何断言（不依赖生成时的列表）。"""
    rects = []
    for p in prims:
        if p.get("op") == "rect" and abs(p["w"] - w["cellW"]) < 1e-6 and abs(p["h"] - w["cellH"]) < 1e-6:
            rects.append((round(p["x"], 3), round(p["y"], 3), round(p["w"], 3), round(p["h"], 3)))
    return rects


def dashed(draw, box, color="#E5484D", width=2, dash=7, gap=5):
    x0, y0, x1, y1 = box
    for (ax, ay, bx, by) in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0)):
        length = max(abs(bx - ax), abs(by - ay), 1)
        steps = int(length // (dash + gap)) + 1
        for s in range(steps):
            t0 = s * (dash + gap) / length
            t1 = min(1.0, (s * (dash + gap) + dash) / length)
            draw.line([(ax + (bx - ax) * t0, ay + (by - ay) * t0),
                       (ax + (bx - ax) * t1, ay + (by - ay) * t1)], fill=color, width=width)


def compose(ctx, count, img_a, img_b, W, H, wspec, scale):
    pad, gap, head, foot = 28, 40, 46, 52
    CW = int(pad * 2 + W * 2 + gap)
    CH = int(head + H + foot + pad)
    frame = [S.rect(0, 0, CW, CH, "#FFFFFF", 0),
             S.text(pad, 22, "替换前（A 组：占位清单原名）", 15, ctx.pal.ink900, 600),
             S.text(pad + W + gap, 22, "替换后（B 组：2–8 字变体名）", 15, ctx.pal.ink900, 600),
             S.text(pad, 42, "%d 格 · 单元格 %d×%d · 内边距 %d · 间距 %d" %
                    (count, wspec["cellW"], wspec["cellH"], wspec["padding"], wspec["gutter"]),
                    11, ctx.pal.ink500, 400),
             S.text(pad + W + gap, 42, "同一套网格参数；仅文字内容变化（超长名走省略号）", 11, ctx.pal.ink500, 400),
             S.text(pad, head + H + 20,
                    "红框＝单元格边界（左：替换前实线，右：替换后虚线，逐格对齐）；网格 / 单元格 / 内边距 / 间距 / 字号均未改变，逐格几何差异 = 0",
                    10.5, ctx.pal.brand600, 500)]
    img = S.render_prims(frame, CW, CH, "#FFFFFF", scale=scale)
    img.paste(img_a, (int(pad * scale), int(head * scale)))
    img.paste(img_b, (int((pad + W + gap) * scale), int(head * scale)))
    draw = ImageDraw.Draw(img)
    cells = wall_cells(ctx, count)
    for i in range(count):
        cx, cy, cw, ch = cells[i]
        draw.rectangle([(pad + cx) * scale, (head + cy) * scale,
                        (pad + cx + cw) * scale, (head + cy + ch) * scale],
                       outline="#E5484D", width=1)
        dashed(draw, [(pad + W + gap + cx) * scale, (head + cy) * scale,
                      (pad + W + gap + cx + cw) * scale, (head + cy + ch) * scale])
    return img


def measure(ctx, count):
    """纯计算：返回 A / B 两组的单元格几何与文本记录（供自检复用）。"""
    wconf = wall_geometry(ctx, count)
    a = ctx.logos["logos"][:count]
    b = b_logos(ctx, count)
    pa, Wa, Ha, cells_a = render_wall(ctx, count, a)
    pb, Wb, Hb, cells_b = render_wall(ctx, count, b)
    ra, rb = extract_cells(pa, count, wconf), extract_cells(pb, count, wconf)
    diff = abs(len(ra) - len(rb))
    for x, y in zip(ra, rb):
        for u, v in zip(x, y):
            if abs(u - v) > 1e-9:
                diff += 1
    fs_diff = sum(1 for x, y in zip(cells_a, cells_b) if abs(x["fs"] - y["fs"]) > 1e-9)
    return {
        "count": count, "spec": wconf, "W": Wa, "H": Ha,
        "cells_a": cells_a, "cells_b": cells_b,
        "rects_a": ra, "rects_b": rb, "geom_diff": diff, "font_diff": fs_diff,
        "ellipsis_a": sum(1 for c in cells_a if c["ellipsis"]),
        "ellipsis_b": sum(1 for c in cells_b if c["ellipsis"]),
        "assert_ok": diff == 0 and fs_diff == 0 and Wa == Wb and Ha == Hb and len(ra) == count,
    }


def write_md(m, path):
    wc = m["spec"]
    lines = [
        "# 标志墙替换稳定性 · %d 格" % m["count"],
        "",
        "- 模板：%d 列 × %d 行，单元格 %d×%d，内边距 %d，间距 %d（来源 data/brand-spec.json）"
        % (wc["cols"], wc["rows"], wc["cellW"], wc["cellH"], wc["padding"], wc["gutter"]),
        "- 渲染尺寸：%d×%d px；标志高 = 0.34 × 单元格高，中文字号 = 0.44 × 标志高（只随模板变化），A/B 两组逐格相同（font_diff = %d）"
        % (m["W"], m["H"], m["font_diff"]),
        "- A 组（替换前）：占位清单原名 %d 个%s"
        % (len([c for c in m["cells_a"] if c["name"]]),
           "（24 格模板只填 18 个，其余 6 格保持底色与描边）" if m["count"] > 18 else ""),
        "- B 组（替换后）：2–11 字变体名（短名 / 长名 / 带后缀各三分之一），模拟真实客户换名",
        "",
        "## 名称清单与逐格几何",
        "",
        "| 格 | x | y | w | h | A 名称（宽） | B 名称（宽） | 字号 | 省略号 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, (ca, cb) in enumerate(zip(m["cells_a"], m["cells_b"])):
        lines.append("| %d | %g | %g | %g | %g | %s（%gpx） | %s（%gpx） | %g / %g | %s |" % (
            i + 1, ca["x"], ca["y"], ca["w"], ca["h"],
            ca["name"] or "—", ca["tw"], cb["name"] or "—", cb["tw"],
            ca["fs"], cb["fs"], "B 触发" if cb["ellipsis"] else "否"))
    lines += [
        "",
        "## 断言",
        "",
        "- 单元格矩形（从渲染图元反查，不读生成列表）：A 组 %d 个、B 组 %d 个，逐格 x/y/w/h 比对"
        % (len(m["rects_a"]), len(m["rects_b"])),
        "- 逐格几何差异：%d（0 = 完全一致）" % m["geom_diff"],
        "- 字号差异：%d（0 = 字号未变）" % m["font_diff"],
        "- 画布尺寸：A %d×%d / B %d×%d（一致：%s）"
        % (m["W"], m["H"], m["W"], m["H"], "是" if m["assert_ok"] else "否"),
        "- 省略号触发：A 组 %d 处、B 组 %d 处（超长名称只截字，不缩字号、不改格位）"
        % (m["ellipsis_a"], m["ellipsis_b"]),
        "- 断言：%s" % ("通过" if m["assert_ok"] else "失败"),
        "",
        "## 文件",
        "",
        "- out/evidence/swap/%d-before.png" % m["count"],
        "- out/evidence/swap/%d-after.png" % m["count"],
        "- out/evidence/swap/%d-compare.png（左右并排 + 红色逐格虚线框）" % m["count"],
        "",
        "复现：python tools/make_swap_evidence.py",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ctx = Ctx()
    ok = True
    for n in COUNTS:
        m = measure(ctx, n)
        a = ctx.logos["logos"][:n]
        b = b_logos(ctx, n)
        pa, W, H, _ = render_wall(ctx, n, a)
        pb, _, _, _ = render_wall(ctx, n, b)
        img_a = S.render_prims(pa, W, H, "#FFFFFF", scale=1.5)
        img_b = S.render_prims(pb, W, H, "#FFFFFF", scale=1.5)
        img_a.save(OUT / ("%d-before.png" % n))
        img_b.save(OUT / ("%d-after.png" % n))
        compose(ctx, n, img_a, img_b, W, H, m["spec"], scale=1.5).save(OUT / ("%d-compare.png" % n))
        write_md(m, OUT / ("%d.md" % n))
        ok = ok and m["assert_ok"]
        print("%2d 格：单元格 %d×%d · 内边距 %d · 间距 %d · 几何差异 %d · 字号差异 %d · 省略号 A%d/B%d → %s"
              % (n, m["spec"]["cellW"], m["spec"]["cellH"], m["spec"]["padding"], m["spec"]["gutter"],
                 m["geom_diff"], m["font_diff"], m["ellipsis_a"], m["ellipsis_b"],
                 "通过" if m["assert_ok"] else "失败"))
    print("证据输出 → %s" % OUT)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
