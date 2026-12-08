# -*- coding: utf-8 -*-
"""第 09–10 页：不规范标志处理流程、占位标志名称清单。"""
from __future__ import annotations

import spec_lib as S
from layout import (MARGIN, PW, dashed_rect, hairline, label, note_list, panel, place_logo,
                    section, wrap_text)

KIND_CN = {"platform": "平台", "host": "主办", "cohost": "协办", "supporter": "支持", "partner": "合作方"}


def page_noncompliant(ctx):
    pal = ctx.pal
    out = []
    out += section(ctx, MARGIN, 140, "", "对方标志不规范时的处理流程", "检测 → 修复 → 降级 → 登记")

    trig = ctx.spec["nonCompliant"]["triggers"]
    for i, t in enumerate(trig):
        x = MARGIN + i * 340
        out.append(panel(x, 164, 322, 132, pal.surface000, 10, pal.line200))
        out.append(S.rect(x + 18, 188, 3, 14, pal.brand600))
        out.append(label(x + 28, 200, t["label"], 11, pal.ink900, 600))
        out.append(label(x + 18, 224, "判定：" + t["rule"], 8.5, pal.ink700))
        out.append(label(x + 18, 242, "处理：", 8.5, pal.ink500))
        # 手工折行
        lines = wrap_text(t["handling"], 8.3, 272)
        for j, ln in enumerate(lines):
            out.append(label(x + 46, 242 + j * 14, ln, 8.3, pal.ink700))

    # 五步流程
    steps = ctx.spec["nonCompliant"]["flow"]
    bw, gap = 184, 12
    y0 = 330
    for i, st in enumerate(steps):
        bx = MARGIN + i * (bw + gap)
        out.append(S.rect(bx, y0, bw, 92, pal.surface050, 8))
        out.append(S.circle(bx + 18, y0 + 20, 10, pal.ink900))
        out.append(label(bx + 18, y0 + 24, str(st["n"]), 9.5, "#FFFFFF", 600, "middle"))
        out.append(label(bx + 34, y0 + 24, st["title"], 10.5, pal.ink900, 600))
        out.append(label(bx + 14, y0 + 46, "执行：" + st["actor"], 8, pal.ink500))
        detail = st["detail"]
        for j in range(3):
            seg = detail[j * 22:(j + 1) * 22]
            if seg:
                out.append(label(bx + 14, y0 + 62 + j * 12, seg, 8, pal.ink700))
        if i < len(steps) - 1:
            out.append(S.poly([[bx + bw + 1, y0 + 40], [bx + bw + 11, y0 + 46], [bx + bw + 1, y0 + 52]],
                              pal.line200))

    # 降级阶梯
    out.append(label(MARGIN, 466, "修复不达标时的替代阶梯（逐级下降，不得跳级、不得自绘对方标志）", 10, pal.ink900, 600))
    ladder = ctx.spec["nonCompliant"]["fallbackLadder"]
    for i, f in enumerate(ladder):
        y = 484 + i * 44
        out.append(S.rect(MARGIN, y, 660, 36, pal.surface000, 6))
        out.append(hairline(MARGIN, y + 36, MARGIN + 660, y + 36, pal.line200, 0.6))
        out.append(label(MARGIN + 10, y + 22, str(f["n"]), 9, pal.brand600, 600))
        out.append(label(MARGIN + 30, y + 22, f["label"], 9.5, pal.ink900, 500))
        out.append(label(MARGIN + 150, y + 22, f["detail"], 8.5, pal.ink700))

    # 文字名称示例
    ex = ctx.by_id["l09"]
    out.append(panel(MARGIN + 690, 484, 321, 128, pal.surface050, 10))
    out.append(label(MARGIN + 708, 506, "第 3 级「文字名称」的落地样式", 8.8, pal.ink500, 500))
    out.append(label(MARGIN + 708, 540, ex["name"], 15, pal.ink900, 500))
    out.append(label(MARGIN + 708, 562, "Noto Sans SC Medium · 15px · 字距 0", 8, pal.ink500))
    out.append(S.rect(MARGIN + 708, 574, 92, 18, "#EEF1F6", 4))
    out.append(label(MARGIN + 716, 587, "合作伙伴", 7.5, pal.ink700, 500))
    out.append(label(MARGIN + 708, 606, "用于标志墙单元格与署名行，与图形标志同基线。", 8, pal.ink500))

    out.append(label(MARGIN, 716, "登记表字段：合作方 / 问题类型 / 来源文件 / 处理方式 / 批准人 / 日期 / 复查结果。",
                     8.5, pal.ink500))
    return out


def page_inventory(ctx):
    pal = ctx.pal
    out = []
    out += section(ctx, MARGIN, 140, "", "占位标志名称清单", "全部为虚构字标，共 18 个")
    out.append(label(MARGIN, 162, "清单是全册唯一允许出现的合作方名称来源；规范页中不会出现清单以外的标志。", 9, pal.ink700))

    colx = [MARGIN, 96, 210, 322, 386, 486, 596, 686, 800, 940]
    heads = ["#", "中文名称", "英文名", "类型", "图形", "墨迹密度 ρ", "显示高度 h", "缩放 s", "限幅"]
    hy = 190
    for i, hd in enumerate(heads):
        out.append(label(colx[i], hy, hd, 8.3, pal.ink500, 500))
    out.append(hairline(MARGIN, hy + 8, PW - MARGIN, hy + 8, pal.line200, 1))

    rows = ctx.report["rows"]
    for i, r in enumerate(rows):
        y = 216 + i * 23
        if i % 2 == 0:
            out.append(S.rect(MARGIN - 6, y - 14, 1011 + 12, 23, pal.surface050, 3))
        lg = ctx.by_id[r["id"]]
        out.append(label(colx[0], y, "%02d" % (i + 1), 8.3, pal.ink500))
        out.append(label(colx[1], y, lg["name"], 9, pal.ink900, 500))
        out.append(label(colx[2], y, lg["latin"], 8.3, pal.ink700))
        out.append(label(colx[3], y, KIND_CN.get(r["kind"], r["kind"]), 8.3, pal.ink700))
        out.append(label(colx[4], y, lg["shape"], 8.3, pal.ink500))
        out.append(label(colx[5], y, "%.3f" % r["density"], 8.3, pal.ink700))
        out.append(label(colx[6], y, "%.1fpx" % r["displayHeight"], 8.3, pal.ink900, 500))
        out.append(label(colx[7], y, "%.3f" % r["scale"], 8.3, pal.ink700))
        out.append(label(colx[8], y, "是" if r["clamped"] else "否", 8.3, pal.ink700))
    out.append(hairline(MARGIN, 216 + len(rows) * 23 - 10, PW - MARGIN, 216 + len(rows) * 23 - 10,
                        pal.line200, 1))

    fy = 216 + len(rows) * 23 + 24
    out.append(panel(MARGIN, fy, 1011, 92, pal.surface050, 10))
    out.append(label(MARGIN + 20, fy + 24, "清单口径", 9.5, pal.ink900, 600))
    out += note_list(ctx, MARGIN + 20, fy + 46, [
        "18 个名称与图形均由仓库脚本生成，纯属虚构，如与真实企业重名纯属巧合。",
        "墨迹密度 ρ = 可见墨迹面积 / 外框面积；显示高度 h = 64 × s，s 由第 4 页公式复算。",
        "替换为真实合作方时，只需替换 data/placeholder-logos.json 并复跑 build.py。",
    ], 8.6, 17)
    return out
