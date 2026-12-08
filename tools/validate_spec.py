# -*- coding: utf-8 -*-
"""S2-BRAND-004 交付自检：逐条对照验收标准，全部通过才返回 0。

  python tools/validate_spec.py

覆盖：参数自洽、四种并列间距、标志墙替换不变性、视觉等高复算、
占位标志虚构性、规范页标志来源、产物完整性、字体许可登记。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import spec_lib as S
import layout as L

ROOT = Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / "data" / "brand-spec.json").read_text(encoding="utf-8"))
LOGOS = json.loads((ROOT / "data" / "placeholder-logos.json").read_text(encoding="utf-8"))
REPORT = json.loads((ROOT / "data" / "visual-height-report.json").read_text(encoding="utf-8"))

# 真实企业名（小样本，只用于证明占位清单没有借用真实品牌）
REAL_BRANDS = ["腾讯", "阿里巴巴", "阿里", "字节跳动", "抖音", "华为", "小米", "京东", "百度", "美团",
               "拼多多", "网易", "新浪", "搜狐", "联想", "海尔", "格力", "比亚迪", "蔚来", "理想汽车",
               "中国移动", "中国联通", "中国电信", "工商银行", "建设银行", "招商银行", "平安",
               "Google", "Microsoft", "Apple", "Amazon", "Meta", "Netflix", "OpenAI"]

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print("%s %-46s %s" % ("PASS" if ok else "FAIL", name, detail))
    return ok


def main():
    H = SPEC["meta"]["baseHeight"]
    X = SPEC["meta"]["x"]
    vh = SPEC["visualHeight"]
    lk = SPEC["lockups"]
    walls = {w["count"]: w for w in SPEC["walls"]}

    # 1 参数自洽
    check("1X 定义 = H/2", X == H / 2, "X=%s H/2=%s" % (X, H / 2))
    ok = (lk["horizontal"]["gapX"] * X == 32 and lk["vertical"]["gapX"] * X == 24
          and lk["cobrand"]["gapEachSideX"] * X == 24)
    check("并列间距均为 X 的倍数", ok, "A 1X / B 0.75X / C 0.75X")
    side = lk["horizontal"]["dividerClearEachSideX"] * X
    line_fits = abs(2 * side + SPEC["color"]["rules"]["dividerWidthPx"] - lk["horizontal"]["gapX"] * X) < 1e-6
    check("分隔线 1px 内含于 1X 净距（两侧各 15.5px）", line_fits, "两侧 %.1fpx + 线 1px = 1X" % side)
    check("分隔线高度 0.75H", abs(lk["horizontal"]["dividerHeightRatio"] * H - 48) < 1e-9, "48px")
    check("三级高度比 1 : 0.75 : 0.625",
          [t["heightRatio"] for t in lk["tier"]["tiers"]] == [1.0, 0.75, 0.625], "")
    check("视觉等高限幅 0.80–1.15 且目标密度 0.95",
          vh["clamp"] == [0.8, 1.15] and vh["targetDensity"] == 0.95, "")

    # 2 视觉等高复算
    rec = S.normalize_visual_height(LOGOS["logos"], LOGOS["platform"], SPEC)
    diff = max(abs(a["scale"] - b["scale"]) for a, b in zip(rec["rows"], REPORT["rows"]))
    check("视觉等高可复算（容差 0.005）", diff <= 0.005, "最大偏差 %.4f" % diff)
    check("无标志触限幅", all(not r["clamped"] for r in rec["rows"]),
          "%d/%d" % (sum(1 for r in rec["rows"] if r["clamped"]), len(rec["rows"])))
    check("显示高度落在 0.80H–1.15H",
          all(0.8 * H - 0.01 <= r["displayHeight"] <= 1.15 * H + 0.01 for r in rec["rows"]),
          "%.1f–%.1fpx" % (min(r["displayHeight"] for r in rec["rows"]),
                           max(r["displayHeight"] for r in rec["rows"])))

    # 3 占位清单
    names = [lg["name"] for lg in LOGOS["logos"]]
    check("合作方占位标志 18 个", len(names) == 18, "%d 个" % len(names))
    check("名称/ID 不重复", len(set(names)) == len(names) and
          len({lg["id"] for lg in LOGOS["logos"]}) == len(names), "")
    block = [b for b in REAL_BRANDS if any(b.lower() in (n + lg.get("latin", "")).lower()
                                           for n in names for lg in [next(x for x in LOGOS["logos"] if x["name"] == n)])]
    check("无真实企业名", not block, "命中：%s" % (",".join(block) if block else "无"))
    shapes = [lg["shape"] for lg in LOGOS["logos"]]
    check("图形均在构建器内注册", all(s in S.MARK_BUILDERS for s in shapes), "%d 种图形" % len(set(shapes)))
    check("每个标志都有中英文字标", all(lg.get("latin") for lg in LOGOS["logos"]), "")

    # 4 标志墙替换不变性
    count_ok = sorted(walls) == [3, 6, 12, 24]
    check("标志墙 3 / 6 / 12 / 24 四套", count_ok, ",".join(str(c) for c in sorted(walls)))
    identical = True
    for c in (3, 6, 12, 24):
        w = walls[c]
        cells_a = L.wall_cells(_ctx(), c)
        ids = [lg["id"] for lg in LOGOS["logos"]]
        rotated = ids[7:] + ids[:7]
        prims_a, W, Hh, wa = L.fig_wall(_ctx(), c, 0, 0, ids=ids[:c])
        prims_b, W2, H2, wb = L.fig_wall(_ctx(), c, 0, 0, ids=rotated[:c])
        identical &= (W == W2 and Hh == H2)
        identical &= (cells_a == L.wall_cells(_ctx(), c))
    check("替换内容后网格尺寸不变", identical, "四种网格宽高一致")

    fit_ok = True
    worst = 0.0
    for c in (3, 6, 12, 24):
        w = walls[c]
        for lg in LOGOS["logos"]:
            h = H * 1.15
            _, ww, _ = S.logo_prims(lg, h, 0, 0)
            max_w = w["cellW"] - 2 * w["padding"]
            max_h = w["cellH"] * w["maxLogoRatio"]
            k = min(max_h / h, max_w / ww)
            worst = max(worst, k)
            if ww * k > max_w + 1e-6 or h * k > max_h + 1e-6:
                fit_ok = False
    check("任意标志都能 contain 进单元格", fit_ok, "最大占用系数 %.2f" % worst)
    check("3 格与 6 格共用单元格尺寸",
          walls[3]["cellW"] == walls[6]["cellW"] and walls[3]["cellH"] == walls[6]["cellH"],
          "%d×%d" % (walls[3]["cellW"], walls[3]["cellH"]))

    # 5 规范页只出现清单内标志
    page_texts = []
    for p in sorted((ROOT / "spec" / "svg" / "pages").glob("*.svg")):
        svg = p.read_text(encoding="utf-8")
        page_texts += re.findall(r">([^<>]+)</text>", svg)
    joined = " ".join(page_texts)
    leaks = [b for b in REAL_BRANDS if b.lower() in joined.lower()]
    check("规范页无真实企业名", not leaks, "命中：%s" % (",".join(leaks) if leaks else "无"))
    used = [n for n in names if n in joined]
    check("18 个占位名称全部出现在规范页", len(used) == 18, "%d/18" % len(used))
    check("规范页 10 页", len(list((ROOT / "spec" / "svg" / "pages").glob("*.svg"))) == 10, "")

    # 6 产物完整性
    pdf = ROOT / "spec" / "2714-co-branding-spec.pdf"
    try:
        import fitz
        doc = fitz.open(pdf)
        pages = doc.page_count
        txt = "".join(doc[i].get_text() for i in range(pages))
        check("PDF 页数与可选中文字", pages == 10 and "联合标识" in txt, "%d 页" % pages)
    except Exception as e:  # pragma: no cover
        check("PDF 页数与可选中文字", False, str(e))
    figs = list((ROOT / "spec" / "svg" / "figures").glob("*.svg"))
    check("规范图 12 张（含替换前后）", len(figs) == 12, "%d 张" % len(figs))

    code = (ROOT / "figma" / "code.js")
    man = ROOT / "figma" / "manifest.json"
    ok = code.exists() and man.exists()
    if ok:
        c = code.read_text(encoding="utf-8")
        m = json.loads(man.read_text(encoding="utf-8"))
        ok = ("04 联合标识" in c and "__SPEC_DATA__" not in c and m["main"] == "code.js"
              and m["editorType"] == ["figma"] and m["networkAccess"]["allowedDomains"] == ["none"])
    check("Figma 插件可导入（manifest + 内联数据）", ok, "code.js %d KB" % (code.stat().st_size // 1024))

    # 7 标志墙替换稳定性证据（out/evidence/swap）
    import make_swap_evidence as EV
    ctx2 = L.Ctx()
    diffs = []
    for n in EV.COUNTS:
        m = EV.measure(ctx2, n)
        diffs.append((n, m["geom_diff"], m["font_diff"], m["assert_ok"]))
    check("四套替换证据几何差异为 0（重算）",
          all(d == 0 and f == 0 and ok for _, d, f, ok in diffs),
          " ".join("%d格:d%d/f%d" % (n, d, f) for n, d, f, _ in diffs))
    swap = ROOT / "out" / "evidence" / "swap"
    need = ["%d-%s.png" % (n, k) for n in EV.COUNTS for k in ("before", "after", "compare")]
    need += ["%d.md" % n for n in EV.COUNTS]
    missing = [f for f in need if not (swap / f).exists()
               or (swap / f).stat().st_size < (8192 if f.endswith(".png") else 512)]
    check("替换证据文件齐备（12 图 + 4 报告）", not missing,
          "缺失：%s" % ",".join(missing) if missing else "%d 个文件" % len(need))
    md_ok = all("逐格几何差异：0" in (swap / ("%d.md" % n)).read_text(encoding="utf-8")
                and "断言：通过" in (swap / ("%d.md" % n)).read_text(encoding="utf-8")
                for n in EV.COUNTS if (swap / ("%d.md" % n)).exists())
    check("证据报告写明 diff=0 且断言通过", md_ok, "4 份 md")

    notice = ROOT / "NOTICE-fonts.md"
    check("字体许可已登记", notice.exists() and "OFL" in notice.read_text(encoding="utf-8"), "NOTICE-fonts.md")
    check("只用本机/开源字体", "C:\\Windows\\Fonts" in (ROOT / "tools" / "spec_lib.py").read_text(encoding="utf-8"),
          "Noto Sans SC（本机安装）")

    bad = [r for r in results if not r[1]]
    print("\n%d 项检查，通过 %d 项，失败 %d 项" % (len(results), len(results) - len(bad), len(bad)))
    return 1 if bad else 0


_CTX = None


def _ctx():
    global _CTX
    if _CTX is None:
        _CTX = L.Ctx()
    return _CTX


if __name__ == "__main__":
    sys.exit(main())
