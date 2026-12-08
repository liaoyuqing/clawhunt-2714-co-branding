# -*- coding: utf-8 -*-
"""第 04–05 页：视觉等高五步、间距与分隔线系统。"""
from __future__ import annotations

import spec_lib as S
from layout import (MARGIN, PW, dim_h, dim_v, dashed_rect, hairline, label, layout_horizontal,
                    note_list, panel, place_logo, scale_group, section)


def _badge(ctx, x, y, n, label_txt, sub=""):
    pal = ctx.pal
    out = [S.circle(x + 13, y - 4, 13, pal.ink900),
           label(x + 13, y, str(n), 11, "#FFFFFF", 600, "middle"),
           label(x + 34, y, label_txt, 11.5, pal.ink900, 600)]
    if sub:
        out.append(label(x + 34 + S.text_width(label_txt, 11.5) + 10, y, sub, 9, pal.ink500))
    return out


def _panel(ctx, x, y, n, title, sub=""):
    pal = ctx.pal
    out = [panel(x, y, 310, 272, pal.surface000, 10, pal.line200)]
    out += _badge(ctx, x + 16, y + 30, n, title, sub)
    return out


def page_visual_height(ctx):
    pal, H = ctx.pal, ctx.h
    out = []
    out += section(ctx, MARGIN, 140, "", "视觉等高：按可见图形面积平衡大小", "5 步，每一步都可复算")
    out.append(label(MARGIN, 160, "外框等宽会让深色、实心标志显大。本规范改用「可见图形面积」对齐，再用辅助框把结果锁回统一高度带。",
                     9.5, pal.ink500))

    cols = [MARGIN, 386, 716]
    rows = [178, 460]

    # 01 量外框
    x, y = cols[0], rows[0]
    out += _panel(ctx, x, y, 1, "量外框")
    prims, w, h = place_logo(ctx, "l01", 48, 0, 0)
    px, py = x + 40, y + 92
    out += S.translate(prims, px, py)
    out.append(dashed_rect(px - 8, py - 8, w + 16, h + 16, pal.brand600, 1, "4 3"))
    out += dim_h(px - 4, px + w + 4, py + h + 26, "w0", pal.brand600, 8.5)
    out += dim_v(py - 4, py + h + 4, px - 22, "h0", pal.brand600, 8.5)
    out.append(label(px - 4, py - 14, "有效框 = 裁掉透明留白后的外框", 8.5, pal.ink500))
    out.append(label(x + 20, y + 212, "留白 > 有效框 15% 时先裁切，再进入第 2 步。", 8.8, pal.ink700))
    out.append(label(x + 20, y + 230, "记下 w0、h0 与墨迹占比 ρ0 作为基线。", 8.8, pal.ink700))

    # 02 辅助框
    x, y = cols[1], rows[0]
    out += _panel(ctx, x, y, 2, "建等高辅助框")
    prims, w, h = place_logo(ctx, "platform", 48, 0, 0)
    px, py = x + 30, y + 90
    out.append(S.rect(px - 14, py - 10, 3 * 48, 68, pal.surface050, 4))
    out += [hairline(px - 14, py, px + 3 * 48 - 14, py, pal.brand600, 1, "4 3"),
            hairline(px - 14, py + 24, px + 3 * 48 - 14, py + 24, pal.brand600, 1, "4 3"),
            hairline(px - 14, py + 48, px + 3 * 48 - 14, py + 48, pal.brand600, 1, "4 3")]
    out += S.translate(prims, px, py)
    out.append(label(px - 14, py - 18, "上参考线", 8, pal.brand600))
    out.append(label(px - 14, py + 62, "下参考线", 8, pal.brand600))
    out.append(label(px + 3 * 48 - 40, py + 20, "中线", 8, pal.brand600))
    out += dim_v(py, py + 48, px - 34, "H = 64", pal.brand600, 8.5)
    out.append(label(x + 20, y + 212, "三条参考线（上 / 中 / 下）+ 3H 宽度边界。", 8.8, pal.ink700))
    out.append(label(x + 20, y + 230, "所有并列标志先放进这条高度带，再做缩放。", 8.8, pal.ink700))

    # 03 算面积（二值化网格）
    x, y = cols[2], rows[0]
    out += _panel(ctx, x, y, 3, "算可见图形面积")
    glyph = 84
    mark = S.MARK_BUILDERS["bolt"](glyph)
    img = S.render_prims(mark, glyph, glyph, scale=1)
    px, py = x + 30, y + 82
    cell = 6
    grid_n = int(glyph / cell)
    out.append(S.rect(px - 5, py - 5, grid_n * cell + 10, grid_n * cell + 10, pal.surface050, 4))
    ink_cells = 0
    for gy in range(grid_n):
        for gx in range(grid_n):
            cx, cy = gx * cell + cell / 2, gy * cell + cell / 2
            r, g, b = img.getpixel((int(cx), int(cy)))
            if r < 200:
                ink_cells += 1
                out.append(S.rect(px + gx * cell, py + gy * cell, cell - 0.8, cell - 0.8, pal.ink700, 0))
    rho = ink_cells / (grid_n * grid_n)
    out.append(label(px + grid_n * cell + 22, py + 18, "ρ = %.2f" % rho, 10, pal.ink900, 600))
    out.append(label(px + grid_n * cell + 22, py + 36, "6px 网格二值化", 8.2, pal.ink500))
    out.append(label(px + grid_n * cell + 22, py + 50, "A = Σ 墨迹像素", 8.2, pal.ink500))
    out.append(label(x + 20, y + 212, "平台标志 A平台 = 0.51H²（实测 0.5106H²），作为唯一基准。", 8.8, pal.ink700))
    out.append(label(x + 20, y + 230, "占位标志逐个量 ρ 与 A，结果写入资产表。", 8.8, pal.ink700))

    # 04 求系数
    x, y = cols[0], rows[1]
    out += _panel(ctx, x, y, 4, "求缩放系数")
    out.append(label(x + 20, y + 58, "s = √(A目标 / A标志)，A目标 = 0.95 × A平台", 9, pal.ink900, 500))
    out.append(label(x + 20, y + 74, "s 限幅 0.80–1.15，显示高度 h = 64 × s", 9, pal.ink900, 500))
    samples = ["l08", "l01", "l17"]
    base = y + 186
    out.append(hairline(x + 20, base, x + 292, base, pal.line200, 1, "3 3"))
    for i, lid in enumerate(samples):
        hh = ctx.dh(lid)
        prims, w, _ = place_logo(ctx, lid, 26, x + 24 + i * 96, base - 26)
        out += prims
        out.append(label(x + 24 + i * 96, base + 14, "h = %.1f" % hh, 8, pal.ink700, 500))
        out.append(label(x + 24 + i * 96, base + 26, "s = %.2f" % ctx.scale[lid], 8, pal.brand600, 500))
    out.append(label(x + 20, y + 232, "18 个占位标志实测 s ∈ [0.87, 1.12]，无一触限幅", 8.5, pal.ink500))
    out.append(label(x + 20, y + 248, "（上排为按 h 缩小的示意，宽度不参与对齐）", 8.2, pal.ink500))

    # 05 光学复核
    x, y = cols[1], rows[1]
    out += _panel(ctx, x, y, 5, "光学复核")
    small = ["l01", "l03", "l05", "l13", "l16", "l18"]
    for i, lid in enumerate(small):
        prims, w, _ = place_logo(ctx, lid, 16, x + 24 + (i % 3) * 92, y + 78 + (i // 3) * 40)
        out += prims
    out.append(label(x + 24, y + 152, "缩到 16px 复看：笔画粘连或字标不可辨即退回重做", 8.5, pal.ink500))
    out.append(S.circle(x + 30, y + 176, 7, pal.ink700))
    out.append(label(x + 44, y + 179, "圆形 / 菱形标志 +4% 视觉面积补偿", 8.8, pal.ink700))
    out.append(label(x + 44, y + 197, "纯字标下移 1–2px 做视觉居中", 8.8, pal.ink700))
    out.append(label(x + 20, y + 228, "三项全过才把 h 锁进标志资产表；未过则回到第 3 步。", 8.8, pal.ink700))
    out.append(label(x + 20, y + 244, "锁定后的 h 是全册唯一允许的显示高度。", 8.8, pal.ink700))

    # 汇总参数卡
    x, y = cols[2], rows[1]
    out.append(panel(x, y, 310, 272, pal.surface050, 10))
    out.append(label(x + 20, y + 32, "参数与实测范围", 11, pal.ink900, 600))
    rows2 = [("平台基准面积 A平台", "0.51H²"), ("目标密度", "0.95 × A平台"),
             ("限幅区间", "0.80 – 1.15"), ("显示高度区间", "55.5 – 71.6px"),
             ("触限幅个数", "0 / 18"), ("复核容差", "±3%")]
    for i, (k, v) in enumerate(rows2):
        out.append(label(x + 20, y + 60 + i * 26, k, 9, pal.ink500))
        out.append(label(x + 290, y + 60 + i * 26, v, 9.5, pal.ink900, 500, anchor="end"))
        out.append(hairline(x + 20, y + 68 + i * 26, x + 290, y + 68 + i * 26, pal.line200, 0.6))
    out.append(label(x + 20, y + 232, "完整 18 行实测表：data/visual-height-report.json", 8.2, pal.ink500))
    out.append(label(x + 20, y + 248, "复算命令：python tools/visual_height.py", 8.2, pal.ink500))
    return out


def page_spacing(ctx):
    pal, H, X = ctx.pal, ctx.h, ctx.X
    out = []
    out += section(ctx, MARGIN, 140, "", "间距与分隔线：以 X 为单位", "1X = H/2 = 32px")

    # X 推导图
    prims, w, h = place_logo(ctx, "platform", H, 0, 0)
    px, py = MARGIN + 60, 200
    out += S.translate(prims, px, py)
    out += dim_v(py, py + H, px - 26, "H = 64", pal.brand600, 9)
    out.append(dashed_rect(px - 6, py + H / 2, w + 12, H / 2, pal.brand600, 1, "4 3"))
    out += dim_v(py + H / 2, py + H, px + w + 18, "X = 32", pal.brand600, 9, left=False)
    out.append(label(px - 6, py - 14, "X 取平台标志视觉高度的一半，向右延展为所有间距的计量单位", 8.8, pal.ink500))

    # 标注写法示例（A 式间隙拆分）
    ey = 322
    out.append(label(MARGIN, ey, "标注写法（A 式）：间隙 = 左侧 0.5X + 分隔线 1px + 右侧 0.5X", 9, pal.ink700))
    L = layout_horizontal(ctx, MARGIN + 40, ey + 26, "l08", False)
    k = 0.62
    prims = S.translate(L["prims"], -L["left"], -L["top"])
    out += S.translate(scale_group(prims, k), MARGIN + 40, ey + 26)
    g0 = MARGIN + 40 + (L["pw"]) * k
    g1 = MARGIN + 40 + (L["pw"] + X) * k
    dy = ey + 26 + H * k + 18
    out += dim_h(g0, g1, dy, "1X = 32px（分隔线 1px 居中于净距内）", pal.brand600, 8.5)
    out.append(label(g1 + 16, dy + 3, "分隔线 1px 不计入 X", 8.2, pal.ink500))

    # 间距表
    tx = 470
    out.append(label(tx, 190, "各并列方式的间距（1× 尺寸）", 10, pal.ink900, 600))
    heads = ["方式", "主间距", "分隔线", "附加间距"]
    colx = [tx, tx + 92, tx + 208, tx + 330]
    for i, hd in enumerate(heads):
        out.append(label(colx[i], 214, hd, 8.5, pal.ink500, 500))
    out.append(hairline(tx, 220, PW - MARGIN, 220, pal.line200, 1))
    rows = [("A 横向", "1X = 32", "1px · line200 · 0.75H", "两侧各 0.5X"),
            ("B 上下", "0.75X = 24", "1px · line200 · 0.5×宽", "—"),
            ("C 联名", "0.75X = 24", "「×」0.5H · ink500", "两侧各 0.75X"),
            ("D 三级", "行内 1X", "无分隔线", "行距 1.5X / 1X")]
    for i, r in enumerate(rows):
        yy = 240 + i * 26
        out.append(label(colx[0], yy, r[0], 9, pal.ink900, 500))
        for j in range(1, 4):
            out.append(label(colx[j], yy, r[j], 9, pal.ink700))
        out.append(hairline(tx, yy + 8, PW - MARGIN, yy + 8, pal.line200, 0.6))

    # 分隔线规格
    out.append(label(tx, 372, "分隔线取自色彩系统，不单独定义新色", 10, pal.ink900, 600))
    sw_y = 406
    out.append(S.rect(tx, sw_y - 26, 74, 46, pal.surface050, 6))
    out.append(S.rect(tx + 36, sw_y - 20, 2, 34, pal.line200, 0))
    out.append(label(tx + 84, sw_y - 8, "line200  #C9D2E0", 9, pal.ink700))
    out.append(label(tx + 84, sw_y + 8, "深底改用 rgba(255,255,255,0.24)", 8.5, pal.ink500))
    out.append(S.rect(tx + 240, sw_y - 20, 34, 34, pal.ink900, 6))
    out.append(S.rect(tx + 256, sw_y - 14, 2, 22, "#FFFFFF", 0))
    out.append(label(tx + 284, sw_y - 6, "反白分隔线", 8.5, pal.ink500))
    out.append(label(tx + 284, sw_y + 9, "只用于深色底", 8.2, pal.ink500))

    # 下方：安全边距 / 最小尺寸 / 标注规则
    out.append(hairline(MARGIN, 470, PW - MARGIN, 470, pal.line200, 1))
    cards = [("安全边距", ["锁合体四周 1.5X = 48px 内不放任何元素", "两个锁合体并排时，边距取两者较大值"]),
             ("最小尺寸", ["印刷：锁合体总高 ≥ 8mm", "数字：锁合体总高 ≥ 32px（1X ≥ 16px）"]),
             ("标注规则", ["所有间距写成 X 的倍数，不写绝对像素", "唯一例外是分隔线 1px（1× 尺寸固定）"])]
    for i, (head, items) in enumerate(cards):
        cx = MARGIN + i * 340
        out.append(panel(cx, 496, 320, 118, pal.surface050, 10))
        out.append(label(cx + 18, 522, head, 10.5, pal.ink900, 600))
        out += note_list(ctx, cx + 18, 548, items, 8.8, 16)

    # 缩放比例尺
    out.append(label(MARGIN, 646, "锁合体缩放时，除分隔线 1px 外所有间距按 X 等比缩放：", 9, pal.ink700))
    for i, kk in enumerate([0.5, 0.75, 1.0, 1.25, 1.5]):
        bx = MARGIN + i * 208
        out.append(panel(bx, 660, 186, 60, pal.surface050, 8))
        bw = 32 * kk * 2.2
        out.append(S.rect(bx + 14, 682, max(bw, 6), 10, pal.brand600, 2))
        out.append(label(bx + 14, 706, "%.0f%%" % (kk * 100), 8.5, pal.ink900, 600))
        out.append(label(bx + 48, 706, "X = %.1fpx" % (kk * 32), 8.5, pal.ink500))
    out.append(label(MARGIN, 740, "低于 50% 的缩放仅用于校样预览，不得进正式物料。", 8.5, pal.ink500))
    return out
