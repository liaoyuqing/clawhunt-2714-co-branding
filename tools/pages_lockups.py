# -*- coding: utf-8 -*-
"""第 01–03 页：封面、A/B 式、C/D 式。"""
from __future__ import annotations

import spec_lib as S
from layout import (MARGIN, PW, dim_h, dim_v, dashed_rect, hairline, label, layout_cobrand,
                    layout_horizontal, layout_tier, layout_vertical, note_list, panel,
                    place_logo, scale_group, section, xbadge)


def page_cover(ctx):
    pal = ctx.pal
    out = []
    lp, lw, lh = place_logo(ctx, "platform", 34, MARGIN, 34)
    out += lp
    out.append(label(MARGIN + lw + 14, 58, "品牌规范  ·  第 04 册", 10, pal.ink500, 500, tracking=0.08))
    out.append(label(PW - MARGIN, 58, "S2-BRAND-004", 10, pal.ink500, 500, anchor="end", tracking=0.08))

    out.append(label(MARGIN, 172, "联合标识", 46, pal.ink900, 600, tracking=0.02))
    out.append(label(MARGIN, 218, "并列规则与合作方标志墙模板", 24, pal.ink700, 400))
    out.append(label(MARGIN, 248, "v1.0.0  ·  2026-12-08  ·  适用于会员空间平台全部对外联合署名物料", 10, pal.ink500))
    out.append(hairline(MARGIN, 272, PW - MARGIN, 272, pal.line200, 1))

    thumbs = [("A", "横向并列", layout_horizontal(ctx, 0, 0, "l01", False)),
              ("B", "上下排列", layout_vertical(ctx, 0, 0, "l03")),
              ("C", "「×」联名", layout_cobrand(ctx, 0, 0, "l02")),
              ("D", "主办 / 协办 / 支持", layout_tier(ctx, 0, 0))]
    for i, (code, name, L) in enumerate(thumbs):
        bx, by = MARGIN + i * 252, 302
        out.append(panel(bx, by, 236, 178, pal.surface050, 10, pal.line200))
        # 按面板可容纳的宽高取比例，保证缩略图不溢出卡片
        k = min(0.62, 200.0 / L["w"], 118.0 / L["h"])
        w, h = L["w"] * k, L["h"] * k
        out += S.translate(scale_group(L["prims"], k), bx + (236 - w) / 2, by + (132 - h) / 2 + 18)
        out.append(label(bx + 14, by + 164, code + "  " + name, 10, pal.ink700, 500))

    out.append(hairline(MARGIN, 518, PW - MARGIN, 518, pal.line200, 1))
    cols = [("间距单位 X", ["1X = 平台标志视觉高度 H 的 1/2", "H = 64px，故 1X = 32px（1× 尺寸）", "所有并列间距一律写成 X 的倍数"]),
            ("视觉等高", ["按可见图形面积平衡，不按外框宽度", "s = √(A目标 / A标志)，限幅 0.80–1.15", "5 步做法，18 个占位标志实测落表"]),
            ("标志墙", ["3 / 6 / 12 / 24 四种固定网格", "单元格、内边距、间距全部锁定", "替换内容不改布局：可替换组件"])]
    for i, (head, items) in enumerate(cols):
        x = MARGIN + i * 330
        out.append(S.rect(x, 542, 3, 12, pal.brand600))
        out.append(label(x + 10, 553, head, 11, pal.ink900, 600))
        out += note_list(ctx, x, 576, items, 9.5, 16)

    out.append(label(MARGIN, 662, "本册所出现的合作方标志全部为虚构占位字标，不对应任何真实企业；名称清单见第 10 页。",
                     9.5, pal.ink500))
    out.append(label(MARGIN, 682, "字体：Noto Sans SC（SIL OFL 1.1）；本册由仓库内脚本生成，可复现、可校验。", 9, pal.ink500))
    return out


def page_lockups_ab(ctx):
    pal, H, X = ctx.pal, ctx.h, ctx.X
    out = []
    out += section(ctx, MARGIN, 140, "A", "横向并列（中间竖分隔线）", "间距 1X = 32px")
    L = layout_horizontal(ctx, MARGIN + 46, 196, "l01")
    out += L["prims"]
    yc = L["yc"]
    out += dim_v(yc - H / 2, yc + H / 2, L["left"] - 26, "H = 64", pal.brand600, 9)
    out += [dashed_rect(L["left"] - 34, yc - H / 2, L["right"] - L["left"] + 76, H, pal.line200, 1, "3 5")]
    out += dim_h(L["left"] + L["pw"], L["right"] - L["qw"], yc + H / 2 + 40, "1X = 32px")
    out += xbadge(L["left"] + L["pw"] + X / 2, yc - H / 2 - 34, "1X", pal.brand600, 9)
    # 分隔线高度：从线右侧引出引线，标注放在整组锁合体之外，避免压住合作方标志
    lx = L["right"] + 20
    ey = yc + H / 2 + 14
    out.append(S.pline([[L["div_x"], yc + L["div_h"] / 2 + 3], [L["div_x"], ey], [lx - 4, ey]], 1, pal.line200))
    out.append(label(lx + 40, yc + 3, "分隔线高 0.75H = 48px", 8, pal.ink500))
    out += dim_v(yc - L["div_h"] / 2, yc + L["div_h"] / 2, lx, "0.75H", pal.brand600, 9, left=False)
    out.append(label(L["left"] - L["clear"], yc + H / 2 + L["clear"] + 12, "安全边距 1.5X（四周等距）", 8.5, pal.ink500))

    bx, by = 700, 158
    out.append(panel(bx, by, 320, 122, pal.surface050, 10))
    out.append(label(bx + 14, by + 22, "分隔线剖面 4×", 9.5, pal.ink500, 500, tracking=0.04))
    zx, zy = bx + 44, by + 58
    out.append(S.rect(zx, zy - 26, 64, 52, pal.surface000, 0))
    out.append(S.rect(zx + 64, zy - 26, 4, 52, pal.line200, 0))
    out.append(S.rect(zx + 68, zy - 26, 64, 52, pal.surface000, 0))
    out += dim_h(zx, zx + 64, zy + 36, "0.5X", pal.brand600, 9)
    out += dim_h(zx + 68, zx + 132, zy + 36, "0.5X", pal.brand600, 9)
    out += [S.pline([[zx + 60, zy - 7], [zx + 76, zy - 7]], 1, pal.ink500),
            label(zx + 82, zy - 3, "1px   line200 #C9D2E0", 8.5, pal.ink700)]
    out.append(label(bx + 14, by + 108, "分隔线恒在 1X 间隙正中，两侧各 15.5px（≈0.5X）。", 8.5, pal.ink500))

    out += section(ctx, 700, 316, "规范", "A 式要点")
    out += note_list(ctx, 700, 338, [
        "并列间距固定 1X = 32px（净距），分隔线位于正中",
        "分隔线：1px、line200、高 0.75H（48px），两侧各 15.5px",
        "两个标志按光学高度带居中，不按基线对齐",
        "锁合体外侧安全边距 1.5X，四周等距",
    ], 9.5, 16)
    out.append(label(700, 402, "适用：官网页脚 / PPT 封面 / 活动背板 / 邮件签名", 8.5, pal.ink500))
    out.append(label(700, 418, "禁用：三个及以上并排（改用标志墙）、分隔线上加装饰", 8.5, pal.ink500))

    out += section(ctx, MARGIN, 424, "B", "上下排列（中间横分隔线）", "行距 0.75X = 24px")
    V = layout_vertical(ctx, MARGIN + 130, 462, "l03")
    out += V["prims"]
    bx0 = MARGIN + 130
    out += dim_v(462, 462 + H, bx0 - 44, "", pal.brand600, 9)
    out += dim_v(462 + H, V["qy"], bx0 - 44, "", pal.brand600, 9, left=True)
    out.append(label(bx0 - 62, 462 + H * 0.5 + 3, "H = 64", 9, pal.brand600, 500, anchor="end"))
    out.append(label(bx0 - 62, 462 + H + V["gap"] * 0.5 + 3, "0.75X", 9, pal.brand600, 500, anchor="end"))
    out.append(label(bx0 + V["div_w"] + 12, V["div_y"] + 14,
                     "分隔线 1px line200 · 宽 0.5 × 平台标志宽 = 94px", 8.5, pal.ink500))

    out += section(ctx, 700, 452, "规范", "B 式要点")
    out += note_list(ctx, 700, 474, [
        "行距 0.75X = 24px，分隔线居中",
        "分隔线宽 = 0.5 × 平台标志宽",
        "上下居中、左对齐，宽度取二者较宽者",
        "最多两层，不做三层堆叠",
    ], 9.5, 16)
    out.append(label(700, 538, "适用：窄侧栏 / 竖版易拉宝 / 小程序头图", 8.5, pal.ink500))

    out.append(panel(700, 556, 367, 148, pal.surface050, 10))
    out.append(label(716, 578, "本页数值（1× 尺寸）", 9.5, pal.ink500, 500))
    rows = [("平台标志视觉高度 H", "64px"), ("间距单位 1X", "32px = H/2"),
            ("A 式并列间距", "32px（含线 1px）"), ("A 式分隔线视觉高度", "48px = 0.75H"),
            ("B 式行距", "24px = 0.75X"), ("B 式分隔线宽", "0.5 × 平台标志宽")]
    for i, (k, v) in enumerate(rows):
        out.append(label(716, 598 + i * 17, k, 9, pal.ink500))
        out.append(label(1050, 598 + i * 17, v, 9, pal.ink900, 500, anchor="end"))
    return out


def page_lockups_cd(ctx):
    pal, H, X = ctx.pal, ctx.h, ctx.X
    out = []
    out += section(ctx, MARGIN, 140, "C", "「×」联名", "× 高 0.5H，两侧各 0.75X")
    C = layout_cobrand(ctx, MARGIN + 46, 190, "l02")
    out += C["prims"]
    yc = C["yc"]
    out += dim_h(C["left"] + C["pw"], C["sign_x"] - 2, yc + H / 2 + 36, "0.75X", pal.brand600, 9)
    out += dim_h(C["sign_x"] + C["sign_w"] + 2, C["qx"], yc + H / 2 + 36, "0.75X", pal.brand600, 9)
    out.append(dashed_rect(C["sign_x"] - 4, yc - C["sign_size"] / 2, C["sign_w"] + 8, C["sign_size"],
                           pal.brand600, 1, "3 3"))
    out.append(label(C["sign_x"] + C["sign_w"] / 2, yc - C["sign_size"] / 2 - 7, "0.5H", 8.5, pal.brand600, 500,
                     anchor="middle"))
    out.append(label(C["left"] + C["pw"] + 2, yc - H / 2 - 14, "「×」色 = ink500 #5A6579 · 不加粗不描边", 8.5, pal.ink500))

    out += section(ctx, 700, 158, "规范", "C 式要点")
    out += note_list(ctx, 700, 180, [
        "乘号「×」，不用 + / & / ·",
        "「×」高 0.5H，颜色 ink500，不加粗不描边",
        "两侧间距各 0.75X = 24px",
        "两侧标志仍按各自视觉等高系数显示",
    ], 9.5, 16)
    out.append(label(700, 244, "适用：联合活动 / 联名权益卡 / 联合出品内容", 8.5, pal.ink500))

    out += section(ctx, MARGIN, 330, "D", "主办 / 协办 / 支持 三级", "高度比 1 : 0.75 : 0.625")
    T = layout_tier(ctx, MARGIN + 10, 366)
    out += T["prims"]
    dx1 = MARGIN + 10 + T["w"] + 12
    for b in T["bands"]:
        tag = {"host": "1.0H", "cohost": "0.75H", "supporter": "0.625H"}[b["key"]]
        out += dim_v(b["y"], b["y"] + b["h"], dx1, tag, pal.brand600, 9, left=False)
    for b1, b2, t in [(T["bands"][0], T["bands"][1], "1.5X"), (T["bands"][1], T["bands"][2], "1X")]:
        out += dim_v(b1["y"] + b1["h"], b2["y"], MARGIN + 40, t, pal.ink500, 8.5)

    out += section(ctx, 700, 366, "规范", "D 式要点")
    out += note_list(ctx, 700, 388, [
        "主办行 = 1.0H，协办 = 0.75H，支持 = 0.625H",
        "主办行与协办行之间 1.5X，协办行与支持行之间 1X",
        "每级仍套用该标志自身的视觉等高系数",
        "行内项目间距 1X，左侧层级标签宽 48px",
    ], 9.5, 16)
    out.append(label(700, 452, "适用：活动海报 / 会议背板 / 新闻通稿图", 8.5, pal.ink500))

    out.append(panel(700, 470, 367, 92, pal.surface050, 10))
    out.append(label(716, 492, "D 式高度推导", 9.5, pal.ink500, 500))
    out += note_list(ctx, 716, 512, [
        "1.0H = 64px，0.75H = 48px，0.625H = 40px",
        "三级之外不再增加「赞助」等第四层",
    ], 9, 15)

    out += section(ctx, 700, 596, "禁止", "常见错误")
    out.append(label(700, 620, "· 用「+」「&」「·」代替「×」，或把「×」放大到 1H", 9, pal.ink700))
    out.append(label(700, 638, "· 主办方超过 2 家仍硬排，或每行塞进 5 家以上", 9, pal.ink700))
    out.append(label(700, 656, "· 分隔线贴住标志边缘（两侧必须各留 0.5X）", 9, pal.ink700))
    out.append(label(700, 674, "· 把三级标识写成同一高度，失去主办/协办的层级", 9, pal.ink700))
    return out
