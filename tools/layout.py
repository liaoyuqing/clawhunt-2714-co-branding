# -*- coding: utf-8 -*-
"""联合标识规范的几何层：上下文、标注图元、四种并列布局、标志墙网格。"""
from __future__ import annotations

import math

import spec_lib as S

PW, PH = 1123, 793          # A4 横向 @96dpi
MARGIN = 56


class Ctx:
    """一次性装载 spec / 占位标志 / 视觉等高结果。"""

    def __init__(self):
        self.spec = S.load_spec()
        self.logos = S.load_logos()
        self.pal = S.Palette(self.spec["color"])
        self.platform = self.logos["platform"]
        self.by_id = {lg["id"]: lg for lg in self.logos["logos"]}
        self.report = S.normalize_visual_height(self.logos["logos"], self.platform, self.spec)
        self.scale = {r["id"]: r["scale"] for r in self.report["rows"]}
        self.h = self.spec["meta"]["baseHeight"]
        self.X = self.spec["meta"]["x"]

    def logo(self, lid):
        return self.platform if lid == "platform" else self.by_id[lid]

    def dh(self, lid, ratio=1.0):
        s = 1.0 if lid == "platform" else self.scale[lid]
        return self.h * ratio * s


# ------------------------------------------------------------ 基础图元
def wrap_text(s, size, max_w):
    """按实际渲染宽度折行（中英混排都不会溢出）。"""
    lines, cur = [], ""
    for ch in s:
        if S.text_width(cur + ch, size) > max_w and cur:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def label(x, y, s, size=11, color="#5A6579", weight=400, anchor="start", tracking=0.0, family=None):
    return S.text(x, y, s, size, color, weight, anchor, tracking, family=family)


def hairline(x1, y1, x2, y2, color="#C9D2E0", w=1, dash=None):
    p = S.pline([[x1, y1], [x2, y2]], w, color)
    p["cap"] = "butt"
    if dash:
        p["dash"] = dash
    return p


def dashed_rect(x, y, w, h, color="#C9D2E0", sw=1, dash="4 4", rx=0):
    return {"op": "dashrect", "x": x, "y": y, "w": w, "h": h, "stroke": color, "sw": sw, "dash": dash, "rx": rx}


def panel(x, y, w, h, fill="#F5F7FA", rx=14, stroke=None):
    if stroke:
        return {"op": "panel", "x": x, "y": y, "w": w, "h": h, "fill": fill, "stroke": stroke, "rx": rx}
    return S.rect(x, y, w, h, fill, rx)


def arrow_head(x, y, direction, color, size=5):
    d = {"right": [[x, y], [x - size, y - size * 0.55], [x - size, y + size * 0.55]],
         "left": [[x, y], [x + size, y - size * 0.55], [x + size, y + size * 0.55]],
         "up": [[x, y], [x - size * 0.55, y + size], [x + size * 0.55, y + size]],
         "down": [[x, y], [x - size * 0.55, y - size], [x + size * 0.55, y - size]]}[direction]
    return S.poly(d, color)


def dim_h(x1, x2, y, text_s, color="#1F4FD1", size=10, above=True, ticks=6):
    out = [S.pline([[x1, y - ticks / 2], [x1, y + ticks / 2]], 1, color),
           S.pline([[x2, y - ticks / 2], [x2, y + ticks / 2]], 1, color),
           S.pline([[x1, y], [x2, y]], 1, color)]
    if x2 - x1 > 14:
        out += [arrow_head(x1, y, "left", color, 4), arrow_head(x2, y, "right", color, 4)]
    tx = (x1 + x2) / 2
    ty = y - 7 if above else y + 16
    w = S.text_width(text_s, size)
    out.append(S.rect(tx - w / 2 - 4, ty - size + 1, w + 8, size + 3, "#FFFFFF", 2))
    out.append(label(tx, ty, text_s, size, color, 500, "middle"))
    return out


def dim_v(y1, y2, x, text_s, color="#1F4FD1", size=10, left=True, ticks=6):
    out = [S.pline([[x - ticks / 2, y1], [x + ticks / 2, y1]], 1, color),
           S.pline([[x - ticks / 2, y2], [x + ticks / 2, y2]], 1, color),
           S.pline([[x, y1], [x, y2]], 1, color)]
    if y2 - y1 > 14:
        out += [arrow_head(x, y1, "up", color, 4), arrow_head(x, y2, "down", color, 4)]
    tx = x - 8 if left else x + 8
    ty = (y1 + y2) / 2 + size / 3
    w = S.text_width(text_s, size)
    if left:
        out.append(S.rect(tx - w - 4, ty - size + 1, w + 8, size + 3, "#FFFFFF", 2))
        out.append(label(tx, ty, text_s, size, color, 500, "end"))
    else:
        out.append(S.rect(tx - 4, ty - size + 1, w + 8, size + 3, "#FFFFFF", 2))
        out.append(label(tx, ty, text_s, size, color, 500, "start"))
    return out


def xbadge(x, y, s="1X", color="#1F4FD1", size=10):
    w = S.text_width(s, size) + 12
    return [S.rect(x - w / 2, y - size - 3, w, size + 9, color, 9),
            label(x, y + 1, s, size, "#FFFFFF", 600, "middle")]


def chip(x, y, s, color="#5A6579", bg="#EEF1F6", size=9.5, pad=8):
    w = S.text_width(s, size) + pad * 2
    return [S.rect(x, y - size - 3, w, size + 9, bg, 8), label(x + pad, y + 1, s, size, color, 500)], w


def note_list(ctx, x, y, items, size=10, leading=17, color=None, bullet="#1F4FD1"):
    pal = ctx.pal
    out = []
    for i, it in enumerate(items):
        yy = y + i * leading
        out.append(S.circle(x + 2.6, yy - 2.6, 1.5, bullet))
        out.append(label(x + 11, yy, it, size, color or pal.ink700))
    return out


def section(ctx, x, y, code, title, sub=""):
    pal = ctx.pal
    head = code + "  " + title if code else title
    out = [S.rect(x, y - 9, 3, 16, pal.brand600), label(x + 12, y + 3, head, 13, pal.ink900, 600)]
    if sub:
        out.append(label(x + 12 + S.text_width(head, 13) + 14, y + 3, sub, 9.5, pal.ink500))
    return out


# ------------------------------------------------------------ 标志摆放
def place_logo(ctx, lid, height, x, y_top, color=None):
    lg = ctx.logo(lid)
    return S.logo_prims(lg, height, x, y_top, color or ctx.pal.ink900, ctx.pal.surface000)


def place_logo_centered(ctx, lid, height, x, y_center, color=None):
    return place_logo(ctx, lid, height, x, y_center - height / 2, color)


# ------------------------------------------------------------ 四种并列布局
def layout_horizontal(ctx, ox, oy, partner="l01", with_clear=True):
    pal, H, X = ctx.pal, ctx.h, ctx.X
    cfg = ctx.spec["lockups"]["horizontal"]
    yc = oy + H / 2
    p_prims, pw, _ = place_logo_centered(ctx, "platform", H, ox, yc)
    qh = ctx.dh(partner)
    qx = ox + pw + X
    q_prims, qw, _ = place_logo_centered(ctx, partner, qh, qx, yc)
    div_x = ox + pw + X / 2
    div_h = H * cfg["dividerHeightRatio"]
    div = [S.rect(div_x - cfg["dividerWidthPx"] / 2, yc - div_h / 2, cfg["dividerWidthPx"], div_h, pal.line200)]
    total_w = pw + X + qw
    cs = ctx.spec["guardrails"]["clearSpaceX"] * X
    clear = []
    if with_clear:
        clear = [dashed_rect(ox - cs, yc - H / 2 - cs, total_w + 2 * cs, H + 2 * cs, pal.line200, 1, "5 5")]
    return {"prims": clear + p_prims + div + q_prims, "w": total_w, "h": H, "yc": yc,
            "pw": pw, "qw": qw, "qx": qx, "qh": qh, "div_x": div_x, "div_h": div_h,
            "left": ox, "right": ox + total_w, "clear": cs, "top": yc - H / 2, "bottom": yc + H / 2}


def layout_vertical(ctx, ox, oy, partner="l03"):
    pal, H, X = ctx.pal, ctx.h, ctx.X
    cfg = ctx.spec["lockups"]["vertical"]
    p_prims, pw, _ = place_logo(ctx, "platform", H, ox, oy)
    gap = cfg["gapX"] * X
    qh = ctx.dh(partner)
    qy = oy + H + gap
    q_prims, qw, _ = place_logo(ctx, partner, qh, ox, qy)
    div_y = oy + H + gap / 2
    div_w = pw * cfg["dividerWidthRatio"]
    div = [S.rect(ox, div_y - cfg["dividerWidthPx"] / 2, div_w, cfg["dividerWidthPx"], pal.line200)]
    return {"prims": p_prims + div + q_prims, "w": max(pw, qw), "h": (qy + qh) - oy,
            "pw": pw, "qw": qw, "gap": gap, "div_y": div_y, "div_w": div_w,
            "top": oy, "qy": qy, "qh": qh, "bottom": qy + qh}


def layout_cobrand(ctx, ox, oy, partner="l02"):
    pal, H, X = ctx.pal, ctx.h, ctx.X
    cfg = ctx.spec["lockups"]["cobrand"]
    yc = oy + H / 2
    p_prims, pw, _ = place_logo_centered(ctx, "platform", H, ox, yc)
    gap = cfg["gapEachSideX"] * X
    sign_size = H * cfg["signHeightRatio"]
    sign_x = ox + pw + gap
    sign_w = S.text_width("×", sign_size)
    qx = sign_x + sign_w + gap
    qh = ctx.dh(partner)
    sign = [label(sign_x, yc + sign_size * 0.36, "×", sign_size, pal.ink500, 400)]
    q_prims, qw, _ = place_logo_centered(ctx, partner, qh, qx, yc)
    return {"prims": p_prims + sign + q_prims, "w": (qx + qw) - ox, "h": H, "yc": yc,
            "pw": pw, "qw": qw, "sign_x": sign_x, "sign_w": sign_w, "sign_size": sign_size,
            "qx": qx, "qh": qh, "gap": gap, "left": ox, "right": qx + qw, "top": yc - H / 2}


def layout_tier(ctx, ox, oy, rows=None):
    pal, H, X = ctx.pal, ctx.h, ctx.X
    cfg = ctx.spec["lockups"]["tier"]
    rows = rows or {"host": ["platform", "l01"], "cohost": ["l03", "l04", "l05"],
                    "supporter": ["l06", "l07", "l08"]}
    label_w = cfg["labelWidthPx"]
    out, y, widths, bands = [], oy, [], []
    for tier in cfg["tiers"]:
        key, ratio = tier["key"], tier["heightRatio"]
        ids = rows[key]
        row_h = H * ratio
        x = ox + label_w + cfg["labelGapX"] * X
        out.append(label(ox, y + row_h / 2 + 4, tier["label"], 11, pal.ink500, 500))
        start = x
        for i, lid in enumerate(ids):
            h = ctx.dh(lid, ratio)
            prims, w, _ = place_logo(ctx, lid, h, x, y + (row_h - h) / 2)
            out += prims
            x += w + (cfg["itemGapX"] * X if i < len(ids) - 1 else 0)
        widths.append(x - ox)
        bands.append({"key": key, "ratio": ratio, "y": y, "h": row_h, "x0": start, "x1": x})
        y += row_h + tier["gapAfterX"] * X
    return {"prims": out, "w": max(widths), "h": y - oy - cfg["tiers"][-1]["gapAfterX"] * X, "bands": bands}


# ------------------------------------------------------------ 标志墙
def wall_geometry(ctx, count):
    for w in ctx.spec["walls"]:
        if w["count"] == count:
            return w
    raise KeyError(count)


def wall_size(w):
    return (w["cols"] * w["cellW"] + (w["cols"] - 1) * w["gutter"],
            w["rows"] * w["cellH"] + (w["rows"] - 1) * w["gutter"])


def wall_cells(ctx, count):
    """返回每个单元格的矩形（与内容无关，替换内容不改变它）。"""
    w = wall_geometry(ctx, count)
    cells = []
    for i in range(count):
        col, row = i % w["cols"], i // w["cols"]
        cells.append((col * (w["cellW"] + w["gutter"]), row * (w["cellH"] + w["gutter"]), w["cellW"], w["cellH"]))
    return cells


def fig_wall(ctx, count, ox, oy, ids=None, surface=True, gutter_fill=None, show_grid=True):
    pal = ctx.pal
    w = wall_geometry(ctx, count)
    ids = ids or [lg["id"] for lg in ctx.logos["logos"]][:count]
    W, H = wall_size(w)
    prims = []
    if surface:
        prims.append(S.rect(ox, oy, W, H, pal.surface050, 0))
    mono = pal.get(ctx.spec["color"]["rules"]["monoLogoColor"])
    for i, (cx, cy, cw, ch) in enumerate(wall_cells(ctx, count)):
        prims.append(S.rect(ox + cx, oy + cy, cw, ch, pal.surface000, 0))
        # 单元格描边：让白色单元格与页面白底可分辨，也标出「锁定」的格位
        prims.append({"op": "dashrect", "x": ox + cx + 0.5, "y": oy + cy + 0.5, "w": cw - 1, "h": ch - 1,
                      "stroke": "#DFE5EF", "sw": 1, "dash": None, "rx": 0})
        if i >= len(ids):
            continue
        lid = ids[i]
        max_h = ch * w["maxLogoRatio"]
        max_w = cw - 2 * w["padding"]
        h = ctx.dh(lid)
        _, natw, _ = S.logo_prims(ctx.logo(lid), h, 0, 0)
        k = min(max_h / h, max_w / natw)
        hh = h * k
        prims_l, ww, _ = place_logo(ctx, lid, hh, 0, 0, mono)
        prims += S.translate(prims_l, ox + cx + (cw - ww) / 2, oy + cy + (ch - hh) / 2)
    return prims, W, H, w


def scale_group(prims, k):
    out = []
    for p in prims:
        q = dict(p)
        op = q["op"]
        if op in ("rect", "text"):
            q["x"] = q["x"] * k
            q["y"] = q["y"] * k
            if op == "rect":
                q["w"] *= k
                q["h"] *= k
                q["rx"] = q.get("rx", 0) * k
            else:
                q["size"] *= k
                q["tracking"] = q.get("tracking", 0) * k
        elif op in ("circle", "ring", "arc"):
            q["cx"] *= k
            q["cy"] *= k
            q["r"] *= k
            if "sw" in q:
                q["sw"] *= k
        elif op in ("poly", "pline"):
            q["pts"] = [[x * k, y * k] for x, y in q["pts"]]
            if "sw" in q:
                q["sw"] *= k
        elif op in ("dashrect", "panel"):
            q["x"] *= k
            q["y"] *= k
            q["w"] *= k
            q["h"] *= k
            if "sw" in q:
                q["sw"] *= k
            if "rx" in q:
                q["rx"] *= k
        out.append(q)
    return out
