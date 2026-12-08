# -*- coding: utf-8 -*-
"""联合标识规范生成库：几何图元、虚构占位标志、SVG 渲染与可见面积测量。

所有图元最终都会同时被两种渲染器消费：
  1) SVG 字符串（浏览器 / 矢量打印）
  2) PIL 位图（可见墨迹面积测量、替换前后截图复核）
两种渲染器共用同一份图元定义，保证“规范图里的样子”与“量出来的面积”是同一几何。
"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

FONT_STACK = "Noto Sans SC, Source Han Sans CN, Microsoft YaHei, sans-serif"
FONT_FILE = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
_MEASURE_CACHE = {}


# ---------------------------------------------------------------- 调色板
def load_spec():
    return json.loads((DATA / "brand-spec.json").read_text(encoding="utf-8"))


def load_logos():
    return json.loads((DATA / "placeholder-logos.json").read_text(encoding="utf-8"))


class Palette:
    def __init__(self, color: dict):
        self.raw = color
        self.ink900 = color["ink900"]
        self.ink700 = color["ink700"]
        self.ink500 = color["ink500"]
        self.line200 = color["line200"]
        self.surface000 = color["surface000"]
        self.surface050 = color["surface050"]
        self.brand600 = color["brand600"]

    def get(self, key: str) -> str:
        return self.raw.get(key, key)


# ---------------------------------------------------------------- 字体度量
def _font(size: int):
    key = int(round(size))
    if key not in _MEASURE_CACHE:
        _MEASURE_CACHE[key] = ImageFont.truetype(FONT_FILE, max(1, key))
    return _MEASURE_CACHE[key]


def text_width(text: str, size: float, tracking: float = 0.0) -> float:
    if not text:
        return 0.0
    f = _font(size)
    w = f.getlength(text)
    return w + tracking * max(0, len(text) - 1)


# ---------------------------------------------------------------- 图元
def rect(x, y, w, h, fill, rx=0.0, opacity=None):
    return {"op": "rect", "x": x, "y": y, "w": w, "h": h, "fill": fill, "rx": rx, "opacity": opacity}


def circle(cx, cy, r, fill, opacity=None):
    return {"op": "circle", "cx": cx, "cy": cy, "r": r, "fill": fill, "opacity": opacity}


def ring(cx, cy, r, sw, fill, opacity=None):
    return {"op": "ring", "cx": cx, "cy": cy, "r": r, "sw": sw, "fill": fill, "opacity": opacity}


def poly(pts, fill, opacity=None):
    return {"op": "poly", "pts": [list(p) for p in pts], "fill": fill, "opacity": opacity}


def pline(pts, sw, fill, cap="round", opacity=None):
    return {"op": "pline", "pts": [list(p) for p in pts], "sw": sw, "fill": fill, "cap": cap, "opacity": opacity}


def arc(cx, cy, r, start, end, sw, fill, opacity=None):
    return {"op": "arc", "cx": cx, "cy": cy, "r": r, "start": start, "end": end, "sw": sw, "fill": fill, "opacity": opacity}


def text(x, y, s, size, fill, weight=400, anchor="start", tracking=0.0, opacity=None, family=None):
    return {"op": "text", "x": x, "y": y, "s": s, "size": size, "fill": fill, "weight": weight,
            "anchor": anchor, "tracking": tracking, "opacity": opacity, "family": family or FONT_STACK}


def translate(prims, dx, dy):
    out = []
    for p in prims:
        q = dict(p)
        if q["op"] in ("rect", "text", "dashrect", "panel"):
            q["x"] = q["x"] + dx
            q["y"] = q["y"] + dy
        elif q["op"] in ("circle", "ring", "arc"):
            q["cx"] = q["cx"] + dx
            q["cy"] = q["cy"] + dy
        elif q["op"] in ("poly", "pline"):
            q["pts"] = [[px + dx, py + dy] for px, py in q["pts"]]
        out.append(q)
    return out


# ---------------------------------------------------------------- SVG 输出
def _f(v):
    return ("%.3f" % float(v)).rstrip("0").rstrip(".")


def svg_escape(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def prim_to_svg(p) -> str:
    op = p["op"]
    fill = p.get("fill", "#000")
    op_attr = ' opacity="%s"' % _f(p["opacity"]) if p.get("opacity") is not None else ""
    if op == "rect":
        rx = ' rx="%s"' % _f(p["rx"]) if p.get("rx") else ""
        return ('<rect x="%s" y="%s" width="%s" height="%s"%s fill="%s"%s/>'
                % (_f(p["x"]), _f(p["y"]), _f(p["w"]), _f(p["h"]), rx, fill, op_attr))
    if op == "circle":
        return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (_f(p["cx"]), _f(p["cy"]), _f(p["r"]), fill, op_attr)
    if op == "ring":
        return ('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'
                % (_f(p["cx"]), _f(p["cy"]), _f(p["r"]), fill, _f(p["sw"]), op_attr))
    if op == "poly":
        pts = " ".join("%s,%s" % (_f(x), _f(y)) for x, y in p["pts"])
        return '<polygon points="%s" fill="%s"%s/>' % (pts, fill, op_attr)
    if op == "pline":
        pts = " ".join("%s,%s" % (_f(x), _f(y)) for x, y in p["pts"])
        return ('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="%s" stroke-linejoin="round"%s/>'
                % (pts, fill, _f(p["sw"]), p.get("cap", "round"), op_attr))
    if op == "arc":
        cx, cy, r = p["cx"], p["cy"], p["r"]
        a0, a1 = math.radians(p["start"]), math.radians(p["end"])
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        large = 1 if abs(p["end"] - p["start"]) > 180 else 0
        return ('<path d="M %s %s A %s %s 0 %d 1 %s %s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>'
                % (_f(x0), _f(y0), _f(r), _f(r), large, _f(x1), _f(y1), fill, _f(p["sw"]), op_attr))
    if op == "text":
        anchor = p.get("anchor", "start")
        ls = ' letter-spacing="%s"' % _f(p["tracking"]) if p.get("tracking") else ""
        fam = p.get("family", FONT_STACK)
        return ('<text x="%s" y="%s" font-family="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s%s>%s</text>'
                % (_f(p["x"]), _f(p["y"]), fam, _f(p["size"]), p.get("weight", 400), fill, anchor, ls, op_attr,
                   svg_escape(p["s"])))
    if op == "dashrect":
        dash = ' stroke-dasharray="%s"' % p.get("dash", "4 4") if p.get("dash") else ""
        rx = ' rx="%s"' % _f(p.get("rx", 0)) if p.get("rx") else ""
        return ('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s%s%s/>'
                % (_f(p["x"]), _f(p["y"]), _f(p["w"]), _f(p["h"]), p.get("stroke", "#C9D2E0"), _f(p.get("sw", 1)),
                   dash, rx, op_attr))
    if op == "panel":
        rx = ' rx="%s"' % _f(p.get("rx", 0)) if p.get("rx") else ""
        return ('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="1"%s%s/>'
                % (_f(p["x"]), _f(p["y"]), _f(p["w"]), _f(p["h"]), fill, p.get("stroke", "#C9D2E0"), rx, op_attr))
    raise ValueError("unknown op " + op)


def prims_to_svg(prims) -> str:
    return "\n  ".join(prim_to_svg(p) for p in prims)


def svg_document(w, h, body: str, bg="#FFFFFF") -> str:
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">\n'
            '<rect x="0" y="0" width="%d" height="%d" fill="%s"/>\n%s\n</svg>\n') % (w, h, w, h, w, h, bg, body)


# ---------------------------------------------------------------- 虚构标志图形
def _mk_bars(s):
    return [rect(8, 34, 18, 54, "INK", 5), rect(39, 10, 18, 78, "INK", 5), rect(70, 24, 18, 64, "INK", 5)]


def _mk_diamond(s):
    return [poly([[50, 4], [82, 50], [50, 50]], "INK"), poly([[50, 96], [18, 50], [50, 50]], "INK"),
            poly([[50, 4], [50, 50], [18, 50]], "INK"), poly([[82, 50], [50, 96], [50, 50]], "INK")]


def _mk_rings(s):
    return [ring(50, 50, 40, 11, "INK"), ring(50, 50, 21, 10, "INK"), circle(50, 50, 6.5, "INK")]


def _mk_hex(s):
    pts = [[50 + 42 * math.cos(math.radians(a)), 50 + 42 * math.sin(math.radians(a))] for a in range(-90, 270, 60)]
    return [poly(pts, "INK"), rect(38, 38, 24, 24, "PAPER", 4), rect(38, 38, 24, 9, "INK", 3)]


def _mk_chevrons(s):
    return [pline([[22, 18], [48, 50], [22, 82]], 16, "INK"), pline([[50, 18], [78, 50], [50, 82]], 16, "INK")]


def _mk_brackets(s):
    return [pline([[34, 12], [14, 12], [14, 88], [34, 88]], 11, "INK"),
            pline([[66, 12], [86, 12], [86, 88], [66, 88]], 11, "INK"),
            circle(50, 50, 8, "INK")]


def _mk_arc(s):
    return [arc(50, 60, 40, 180, 360, 18, "INK"), poly([[50, 2], [78, 44], [22, 44]], "INK")]


def _mk_grid(s):
    return [rect(10, 10, 34, 34, "INK", 7), rect(56, 10, 34, 34, "INK", 7),
            rect(10, 56, 34, 34, "INK", 7), rect(56, 56, 34, 34, "INK", 7)]


def _mk_triangles(s):
    return [poly([[50, 6], [92, 88], [8, 88]], "INK"),
            poly([[50, 40], [74, 80], [26, 80]], "PAPER"),
            poly([[50, 58], [62, 80], [38, 80]], "INK")]


def _mk_blocks(s):
    return [rect(8, 40, 40, 40, "INK", 6), rect(36, 18, 40, 40, "INK", 6), rect(56, 52, 36, 36, "INK", 6)]


def _mk_wave(s):
    return [pline([[6, 62], [26, 34], [46, 62], [66, 34], [90, 58]], 14, "INK"),
            pline([[6, 88], [30, 74], [56, 88], [94, 76]], 11, "INK")]


def _mk_leaf(s):
    return [arc(50, 50, 40, 150, 390, 12, "INK"), pline([[22, 78], [50, 50], [78, 22]], 12, "INK")]


def _mk_bolt(s):
    return [poly([[56, 4], [18, 56], [44, 56], [40, 96], [82, 40], [54, 40]], "INK"),
            poly([[18, 56], [44, 56], [40, 96], [30, 78]], "INK")]


def _mk_cog(s):
    pts = []
    for i in range(8):
        a = math.radians(i * 45)
        pts.append([50 + 24 * math.cos(a), 50 + 24 * math.sin(a)])
    out = [poly([[50 + 44 * math.cos(math.radians(a)), 50 + 44 * math.sin(math.radians(a))]
                 for a in (0, 45, 90, 135, 180, 225, 270, 315)], "INK")]
    out.append(ring(50, 50, 30, 10, "PAPER"))
    out.append(circle(50, 50, 12, "PAPER"))
    out.append(ring(50, 50, 12, 7, "INK"))
    return out


def _mk_sprout(s):
    return [pline([[50, 94], [50, 36]], 16, "INK"),
            arc(31, 40, 25, 200, 340, 17, "INK"),
            arc(69, 28, 25, 200, 340, 17, "INK"),
            circle(50, 18, 14, "INK")]


def _mk_coin(s):
    return [circle(50, 50, 42, "INK"), circle(50, 50, 30, "PAPER"), rect(46, 26, 8, 48, "INK", 3),
            rect(34, 46, 32, 8, "INK", 3)]


def _mk_feather(s):
    return [pline([[22, 82], [80, 16]], 24, "INK"),
            poly([[80, 16], [42, 20], [70, 50]], "INK"),
            poly([[22, 82], [60, 78], [30, 48]], "INK")]


def _mk_stack(s):
    return [rect(10, 14, 80, 18, "INK", 8), rect(10, 41, 80, 18, "INK", 8), rect(10, 68, 80, 18, "INK", 8)]


def _mk_hu_bridge(s):
    return [rect(8, 12, 20, 76, "INK", 7), rect(72, 12, 20, 76, "INK", 7), rect(28, 44, 44, 14, "INK", 0)]


MARK_BUILDERS = {
    "hu-bridge": _mk_hu_bridge,
    "bars": _mk_bars,
    "diamond": _mk_diamond,
    "rings": _mk_rings,
    "hex": _mk_hex,
    "chevrons": _mk_chevrons,
    "brackets": _mk_brackets,
    "arc": _mk_arc,
    "grid": _mk_grid,
    "triangles": _mk_triangles,
    "blocks": _mk_blocks,
    "wave": _mk_wave,
    "leaf": _mk_leaf,
    "bolt": _mk_bolt,
    "cog": _mk_cog,
    "sprout": _mk_sprout,
    "coin": _mk_coin,
    "feather": _mk_feather,
    "stack": _mk_stack,
}

GAP_RATIO = 0.18      # 图形与字标间距 = 0.18h
NAME_RATIO = 0.44     # 中文名字号 = 0.44h
LATIN_RATIO = 0.125   # 英文名字号 = 0.125h


def logo_prims(logo, height, x, y, color=None, paper=None, with_latin=True, align="left"):
    """把一个虚构标志渲染为图元列表；返回 (prims, width, height_used)。"""
    color = color or "INK"
    paper = paper or "PAPER"
    h = float(height)
    mark = MARK_BUILDERS[logo["shape"]](h)
    mark = [dict(p, fill=(color if p["fill"] == "INK" else paper)) for p in mark]
    # 先在 0..100 的图形空间里缩放到 h，再整体平移到目标位置
    mark = [_scale_prim(p, 0.0, 0.0, h / 100.0) for p in mark]
    mark = translate(mark, x, y)

    name_size = NAME_RATIO * h
    latin_size = LATIN_RATIO * h
    name_w = text_width(logo["name"], name_size)
    latin_w = text_width(logo.get("latin", ""), latin_size, tracking=0.06 * latin_size) if with_latin else 0
    text_x = x + h + GAP_RATIO * h
    block_w = max(name_w, latin_w)
    total_w = h + GAP_RATIO * h + block_w

    prims = list(mark)
    if with_latin:
        cap_h = name_size * 0.72 + latin_size * 0.72 + 0.10 * h
        top = y + (h - cap_h) / 2.0
        name_y = top + name_size * 0.78
        latin_y = name_y + name_size * 0.30 + latin_size * 0.95
        prims.append(text(text_x, name_y, logo["name"], name_size, color, logo.get("weight", 500), tracking=0.01 * name_size))
        prims.append(text(text_x, latin_y, logo.get("latin", ""), latin_size, color, 500,
                          tracking=0.08 * latin_size))
    else:
        prims.append(text(text_x, y + h / 2 + name_size * 0.36, logo["name"], name_size, color, logo.get("weight", 500)))
    return prims, total_w, h


def _scale_prim(p, ox, oy, k):
    """把 0..100 空间的图元按 k 缩放并平移到 (ox, oy)。"""
    q = dict(p)
    if q["op"] == "rect":
        q["x"] = ox + q["x"] * k
        q["y"] = oy + q["y"] * k
        q["w"] = q["w"] * k
        q["h"] = q["h"] * k
        q["rx"] = q.get("rx", 0) * k
    elif q["op"] == "circle":
        q["cx"] = ox + q["cx"] * k
        q["cy"] = oy + q["cy"] * k
        q["r"] = q["r"] * k
    elif q["op"] == "ring":
        q["cx"] = ox + q["cx"] * k
        q["cy"] = oy + q["cy"] * k
        q["r"] = q["r"] * k
        q["sw"] = q["sw"] * k
    elif q["op"] == "poly":
        q["pts"] = [[ox + px * k, oy + py * k] for px, py in q["pts"]]
    elif q["op"] == "pline":
        q["pts"] = [[ox + px * k, oy + py * k] for px, py in q["pts"]]
        q["sw"] = q["sw"] * k
    elif q["op"] == "arc":
        q["cx"] = ox + q["cx"] * k
        q["cy"] = oy + q["cy"] * k
        q["r"] = q["r"] * k
        q["sw"] = q["sw"] * k
    return q


# ---------------------------------------------------------------- PIL 渲染（用于面积测量与截图）
def _hex(css):
    css = css.strip()
    if css.startswith("#") and len(css) == 7:
        return tuple(int(css[i:i + 2], 16) for i in (1, 3, 5))
    raise ValueError("unsupported color " + css)


def render_prims(prims, w, h, bg="#FFFFFF", scale=2):
    img = Image.new("RGB", (int(w * scale), int(h * scale)), _hex(bg))
    d = ImageDraw.Draw(img)
    for p in prims:
        op = p["op"]
        col = "INK" if not p.get("fill") else p["fill"]
        if col in ("INK", "PAPER"):
            col = "#121A2B" if col == "INK" else bg
        c = _hex(col)
        if op == "rect":
            box = [p["x"] * scale, p["y"] * scale, (p["x"] + p["w"]) * scale, (p["y"] + p["h"]) * scale]
            if p.get("rx"):
                d.rounded_rectangle(box, radius=p["rx"] * scale, fill=c)
            else:
                d.rectangle(box, fill=c)
        elif op == "circle":
            cx, cy, r = p["cx"] * scale, p["cy"] * scale, p["r"] * scale
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        elif op == "ring":
            cx, cy, r, sw = p["cx"] * scale, p["cy"] * scale, p["r"] * scale, p["sw"] * scale
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c, width=int(round(sw)))
        elif op == "poly":
            d.polygon([(x * scale, y * scale) for x, y in p["pts"]], fill=c)
        elif op == "pline":
            d.line([(x * scale, y * scale) for x, y in p["pts"]], fill=c, width=int(round(p["sw"] * scale)),
                   joint="curve")
        elif op == "arc":
            cx, cy, r = p["cx"] * scale, p["cy"] * scale, p["r"] * scale
            d.arc([cx - r, cy - r, cx + r, cy + r], p["start"], p["end"], fill=c,
                  width=int(round(p["sw"] * scale)))
        elif op == "text":
            f = _font(round(p["size"] * scale))
            anchor = p.get("anchor", "start")
            d.text((p["x"] * scale, p["y"] * scale), p["s"], font=f, fill=c, anchor=("l" + "s" if anchor == "start" else "m" + "s"))
    return img


def measure_ink_area(logo, height=200.0):
    """在白色底上渲染单个标志，返回 (墨迹面积@height, 外框宽, 外框高)。"""
    prims, w, h = logo_prims(logo, height, 2, 2)
    pad = 2
    img = render_prims(prims, w + pad * 2, h + pad * 2, scale=2)
    px = img.load()
    ink = 0
    for yy in range(img.height):
        for xx in range(img.width):
            r, g, b = px[xx, yy]
            if r < 245 or g < 245 or b < 245:
                ink += 1
    scale = 2.0
    return ink / (scale * scale), w, h


def normalize_visual_height(logos, platform, spec):
    """按“可见图形面积等大”计算每个标志的缩放系数与显示高度。"""
    vh = spec["visualHeight"]
    H = float(vh["targetHeightPx"])
    lo, hi = vh["clamp"]
    boost = vh.get("opticalBoost", {})
    base_area, _, _ = measure_ink_area(platform, H)
    target = base_area * float(vh.get("targetDensity", 0.95))
    rows = []
    for lg in logos:
        area, w, h = measure_ink_area(lg, H)
        raw = math.sqrt(target / area) if area > 0 else 1.0
        shape_boost = boost.get("circle" if lg["shape"] in ("rings", "coin") else lg["shape"], 1.0)
        raw *= shape_boost
        s = max(lo, min(hi, raw))
        rows.append({
            "id": lg["id"], "name": lg["name"], "shape": lg["shape"], "kind": lg["kind"],
            "inkAreaAt64": round(area, 1),
            "platformInkAreaAt64": round(base_area, 1),
            "density": round(area / (w * h), 4),
            "rawScale": round(raw, 4), "scale": round(s, 4),
            "clamped": raw != s,
            "displayHeight": round(H * s, 2),
        })
    return {
        "method": vh["method"],
        "targetHeightPx": H,
        "targetDensity": vh.get("targetDensity", 0.95),
        "clamp": [lo, hi],
        "platformInkAreaAt64": round(base_area, 1),
        "rows": rows,
    }
