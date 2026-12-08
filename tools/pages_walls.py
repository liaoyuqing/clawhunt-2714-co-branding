# -*- coding: utf-8 -*-
"""第 06–08 页：3/6/12/24 标志墙模板与替换前后对照。"""
from __future__ import annotations

import spec_lib as S
from layout import (MARGIN, PW, fig_wall, hairline, label, note_list, panel, scale_group,
                    section, wall_cells, wall_geometry, wall_size)


def _wall_block(ctx, count, x, y, k, ids=None, title=None):
    pal = ctx.pal
    prims, W, H, w = fig_wall(ctx, count, 0, 0, ids=ids)
    out = [label(x, y - 12, title or ("标志墙 %d 格" % count), 10.5, pal.ink900, 600)]
    out.append(label(x + S.text_width(title or ("标志墙 %d 格" % count), 10.5) + 12, y - 12,
                     "%d × %d 格  ·  单元格 %d×%d  ·  内边距 %d  ·  间距 %d"
                     % (w["cols"], w["rows"], w["cellW"], w["cellH"], w["padding"], w["gutter"]),
                     8.5, pal.ink500))
    out += S.translate(scale_group(prims, k), x, y)
    return out, W * k, H * k


def page_wall_3_6(ctx):
    pal = ctx.pal
    out = []
    out += section(ctx, MARGIN, 140, "", "标志墙模板：3 格与 6 格", "单元格锁定，替换内容不改布局")
    ids = [lg["id"] for lg in ctx.logos["logos"]]

    b, W, H = _wall_block(ctx, 3, 56 + (1011 - 992 * 0.8) / 2, 200, 0.8, ids[:3], "标志墙 / 3")
    out += b
    out.append(label(MARGIN, 200 + H + 26,
                     "3 格：三列单行，用于「主办 + 两家合作方」的页脚级署名；单格 320×160，内边距 24。", 9, pal.ink700))

    b, W, H = _wall_block(ctx, 6, 56 + (1011 - 992 * 0.8) / 2, 420, 0.8, ids[:6], "标志墙 / 6")
    out += b
    out.append(label(MARGIN, 420 + H + 26,
                     "6 格：三列两行，用于活动页 / 落地页的合作方区块；与 3 格共用同一单元格尺寸，视觉节奏一致。", 9, pal.ink700))
    out.append(label(MARGIN, 420 + H + 44,
                     "单元格底色统一 surface000，墙底 surface050；不留浅灰占位格、不留「虚位」框。", 8.5, pal.ink500))
    return out


def page_wall_12_24(ctx):
    pal = ctx.pal
    out = []
    out += section(ctx, MARGIN, 140, "", "标志墙模板：12 格与 24 格", "高密度场景统一单色化")
    ids = [lg["id"] for lg in ctx.logos["logos"]]

    k = 0.62
    W0, H0 = wall_size(wall_geometry(ctx, 12))
    b, W, H = _wall_block(ctx, 12, 56 + (1011 - W0 * k) / 2, 190, k, ids[:12], "标志墙 / 12")
    out += b
    out.append(label(MARGIN, 190 + H + 22,
                     "12 格：四列三行，单元格 240×120、内边距 20；用于年度报告、招商手册的合作方名录页。", 9, pal.ink700))

    k24 = 0.55
    W0, H0 = wall_size(wall_geometry(ctx, 24))
    y24 = 190 + H + 62
    b, W, H = _wall_block(ctx, 24, 56 + (1011 - W0 * k24) / 2, y24, k24, ids[:24], "标志墙 / 24")
    out += b
    out.append(label(MARGIN, y24 + H + 22,
                     "24 格：六列四行，单元格 160×80、内边距 16；用于展板尾板等远视距场景，客户名单不再逐个视觉等高。", 9, pal.ink700))
    out.append(label(MARGIN, y24 + H + 40,
                     "本图只填入 18 个占位标志，空位保持单元格底色与描边，不补白框、不留「虚位」。", 8.5, pal.ink500))
    return out


def page_replace_demo(ctx):
    pal = ctx.pal
    out = []
    out += section(ctx, MARGIN, 140, "", "替换内容不改布局：前后对照", "单元格矩形逐像素一致")
    before3 = ["l09", "l10", "l11"]
    after3 = ["l12", "l13", "l14"]
    before12 = [lg["id"] for lg in ctx.logos["logos"]][:12]
    after12 = [lg["id"] for lg in ctx.logos["logos"]][6:18]

    k = 0.47
    for i, (t, ids) in enumerate([("替换前 / 3", before3), ("替换后 / 3", after3)]):
        x = MARGIN + i * 520
        b, W, H = _wall_block(ctx, 3, x, 196, k, ids, t)
        out += b
    out.append(label(MARGIN, 300, "同一 3 格模板，换入 3 个全新标志：单元格位置、尺寸、内边距、间距全部不变。", 9, pal.ink700))

    for i, (t, ids) in enumerate([("替换前 / 12", before12), ("替换后 / 12", after12)]):
        x = MARGIN + i * 520
        b, W, H = _wall_block(ctx, 12, x, 372, 0.42, ids, t)
        out += b
    out.append(label(MARGIN, 372 + 384 * 0.42 + 26,
                     "12 格同理：只换单元格内容，网格参数（4 列 × 3 行、240×120、内边距 20、间距 12）全部锁定。", 9, pal.ink700))

    # 校验面板
    py = 588
    out.append(panel(MARGIN, py, 1011, 150, pal.surface050, 10))
    out.append(label(MARGIN + 20, py + 26, "布局不变性校验（仓库测试 tools/validate_spec.py 自动执行）", 10, pal.ink900, 600))
    items = ["单元格矩形：替换前后逐个比对，18 个矩形完全相等",
             "内边距：单元格宽高固定，logo 只做 contain 等比适配，永不拉伸",
             "间距与列数：来自 data/brand-spec.json，与内容无关，换内容不会触发重排",
             "溢出保护：超出最大宽度时等比缩小 logo，不挤动相邻单元格"]
    out += note_list(ctx, MARGIN + 20, py + 52, items, 9, 18)
    out.append(label(MARGIN + 20, py + 132, "对应 Figma：标志墙为组件，单元格为嵌套组件实例；替换时只换实例，不改组件尺寸。", 8.5, pal.ink500))
    return out
