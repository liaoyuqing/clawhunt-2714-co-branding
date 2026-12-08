# -*- coding: utf-8 -*-
"""联合标识规范的唯一构建入口。

  python tools/build.py            # 重新生成 spec/ 与 figma/
  python tools/build.py --check    # 生成到临时目录，与仓库内已提交产物逐字节比对

输出（全部确定，无时间戳、无随机数）：
  spec/svg/figures/*.svg           单张规范图（A/B/C/D、四种标志墙、替换前后）
  spec/svg/pages/p01..p10.svg      10 页 A4 横向规范页
  spec/spec-page.html              打印用中间页
  spec/2714-co-branding-spec.pdf   规范页 PDF（由 Microsoft Edge 无头打印）
  data/visual-height-report.json   18 个占位标志的可见面积与缩放系数
  figma/plugin-data.json           Figma 插件数据（插件构建时内联）
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import spec_lib as S
import layout
from layout import (Ctx, MARGIN, PW, PH, fig_wall, layout_cobrand, layout_horizontal,
                    layout_tier, layout_vertical, scale_group)
import pages_lockups as P1
import pages_system as P2
import pages_walls as P3
import pages_ref as P4

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "spec"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


# ------------------------------------------------------------ 边界框
def bbox_of(prims):
    xs, ys = [], []
    for p in prims:
        op = p["op"]
        if op in ("rect", "dashrect", "panel"):
            xs += [p["x"], p["x"] + p["w"]]
            ys += [p["y"], p["y"] + p["h"]]
        elif op in ("circle", "ring"):
            xs += [p["cx"] - p["r"], p["cx"] + p["r"]]
            ys += [p["cy"] - p["r"], p["cy"] + p["r"]]
        elif op == "arc":
            xs += [p["cx"] - p["r"], p["cx"] + p["r"]]
            ys += [p["cy"] - p["r"], p["cy"] + p["r"]]
        elif op in ("poly", "pline"):
            xs += [pt[0] for pt in p["pts"]]
            ys += [pt[1] for pt in p["pts"]]
        elif op == "text":
            w = S.text_width(p["s"], p["size"], p.get("tracking", 0))
            if p.get("anchor") == "middle":
                xs += [p["x"] - w / 2, p["x"] + w / 2]
            elif p.get("anchor") == "end":
                xs += [p["x"] - w, p["x"]]
            else:
                xs += [p["x"], p["x"] + w]
            ys += [p["y"] - p["size"] * 0.95, p["y"] + p["size"] * 0.25]
    return min(xs), min(ys), max(xs), max(ys)


def figure_svg(ctx, prims, pad=14, bg="#FFFFFF"):
    x0, y0, x1, y1 = bbox_of(prims)
    w = int(round(x1 - x0 + pad * 2))
    h = int(round(y1 - y0 + pad * 2))
    body = S.prims_to_svg(S.translate(prims, pad - x0, pad - y0))
    return S.svg_document(w, h, body, bg)


# ------------------------------------------------------------ 页面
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


def page_chrome(ctx, idx, total, title):
    pal = ctx.pal
    kicker = "品牌规范 · 04 联合标识" if idx > 1 else "S2-BRAND-004 · 联合标识规范"
    return [
        layout.label(MARGIN, 40, kicker, 9.5, pal.ink500, 500, tracking=0.06),
        layout.label(MARGIN, 74, title, 21, pal.ink900, 600),
        layout.label(PW - MARGIN, 40, "v1.0.0 · 2026-12-08", 9, pal.ink500, 400, anchor="end"),
        layout.hairline(MARGIN, 92, PW - MARGIN, 92, pal.line200, 1),
        layout.label(MARGIN, 766, "汇屿空间 · 会员空间平台  品牌规范  S2-BRAND-004", 8.5, pal.ink500),
        layout.label(PW - MARGIN, 766, "04 联合标识  ·  %d / %d" % (idx, total), 8.5, pal.ink500, 400, anchor="end"),
    ]


def build_pages(ctx):
    out = {}
    total = len(PAGES)
    for i, (pid, title, fn) in enumerate(PAGES, start=1):
        body = fn(ctx)
        if i > 1:
            body = page_chrome(ctx, i, total, title) + body
        svg = S.svg_document(PW, PH, S.prims_to_svg(body), "#FFFFFF")
        out[pid] = svg
    return out


# ------------------------------------------------------------ 单张规范图
def build_figures(ctx):
    fig = {}
    L = layout_horizontal(ctx, 60, 100, "l01")
    fig["lockup-A-horizontal"] = figure_svg(ctx, L["prims"])
    V = layout_vertical(ctx, 60, 40, "l03")
    fig["lockup-B-vertical"] = figure_svg(ctx, V["prims"])
    C = layout_cobrand(ctx, 60, 100, "l02")
    fig["lockup-C-cobrand"] = figure_svg(ctx, C["prims"])
    T = layout_tier(ctx, 40, 40)
    fig["lockup-D-tiers"] = figure_svg(ctx, T["prims"])
    for n in (3, 6, 12, 24):
        prims, W, H, w = fig_wall(ctx, n, 0, 0)
        fig["wall-%d" % n] = figure_svg(ctx, prims, pad=8, bg="#FFFFFF")
    before = ["l09", "l10", "l11"]
    after = ["l12", "l13", "l14"]
    for name, ids in (("wall-3-before", before), ("wall-3-after", after)):
        prims, W, H, w = fig_wall(ctx, 3, 0, 0, ids=ids)
        fig[name] = figure_svg(ctx, prims, pad=8)
    b12 = [lg["id"] for lg in ctx.logos["logos"]][:12]
    a12 = [lg["id"] for lg in ctx.logos["logos"]][6:18]
    for name, ids in (("wall-12-before", b12), ("wall-12-after", a12)):
        prims, W, H, w = fig_wall(ctx, 12, 0, 0, ids=ids)
        fig[name] = figure_svg(ctx, prims, pad=8)
    return fig


# ------------------------------------------------------------ 输出
def write_tree(out_dir: Path, pages, figures, report, plugin_data):
    (out_dir / "spec" / "svg" / "pages").mkdir(parents=True, exist_ok=True)
    (out_dir / "spec" / "svg" / "figures").mkdir(parents=True, exist_ok=True)
    (out_dir / "data").mkdir(parents=True, exist_ok=True)
    (out_dir / "figma").mkdir(parents=True, exist_ok=True)
    for pid, svg in pages.items():
        (out_dir / "spec" / "svg" / "pages" / (pid + ".svg")).write_text(svg, encoding="utf-8")
    for name, svg in figures.items():
        (out_dir / "spec" / "svg" / "figures" / (name + ".svg")).write_text(svg, encoding="utf-8")
    (out_dir / "data" / "visual-height-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out_dir / "figma" / "plugin-data.json").write_text(
        json.dumps(plugin_data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def build_plugin(ctx, out_dir: Path):
    data = plugin_data(ctx)
    src = (ROOT / "figma" / "src" / "plugin.js").read_text(encoding="utf-8")
    marker = "/*__SPEC_DATA__*/null"
    if marker not in src:
        raise SystemExit("plugin.js 缺少 %%s 占位" % marker)
    code = src.replace(marker, json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    (out_dir / "figma" / "code.js").write_text(code, encoding="utf-8")


def plugin_data(ctx):
    """Figma 插件用的数据包：所有几何来自同一份 spec 与同一套标志构建器。

    每个标志给出一段 <svg>（0..100 高度的图形本体）与整字标的宽高比，
    插件按目标高度整体缩放，因此 Figma 里的标记与 PDF 里的标记同源同形。
    """
    spec = dict(ctx.spec)
    logos = []
    for lg in [ctx.platform] + ctx.logos["logos"]:
        h = 100.0
        prims, w, _ = S.logo_prims(lg, h, 0, 0, ctx.pal.ink900, ctx.pal.surface000)
        marks = [p for p in prims if p["op"] != "text"]
        x0, y0, x1, y1 = bbox_of(marks)
        mark_w = x1 - x0
        mark_h = y1 - y0
        body = S.prims_to_svg(S.translate(marks, -x0, -y0))
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s" viewBox="0 0 %s %s">%s</svg>'
               % (S._f(mark_w), S._f(mark_h), S._f(mark_w), S._f(mark_h), body))
        logos.append({
            "id": lg["id"], "name": lg["name"], "latin": lg.get("latin", ""),
            "kind": lg["kind"], "shape": lg["shape"], "weight": lg.get("weight", 500),
            "width": round(w / h, 4),
            "markW": round(mark_w / h, 4),
            "markSvg": svg,
            "nameRatio": S.NAME_RATIO, "latinRatio": S.LATIN_RATIO, "gapRatio": S.GAP_RATIO,
            "scale": 1.0 if lg["id"] == "platform" else ctx.scale[lg["id"]],
        })
    return {"spec": spec, "logos": logos, "report": ctx.report, "platformId": "platform"}


def build_html(pages) -> str:
    imgs = "\n".join(
        '  <div class="page"><img src="svg/pages/' + pid + '.svg" alt="' + pid + '"/></div>'
        for pid in pages)
    css = [
        "@page { size: A4 landscape; margin: 0 }",
        "html,body{margin:0;padding:0;background:#fff}",
        ".page{width:297mm;height:210mm;page-break-after:always;overflow:hidden}",
        ".page:last-child{page-break-after:auto}",
        ".page img{width:100%;height:100%;display:block}",
    ]
    head = ('<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">\n'
            "<title>S2-BRAND-004 联合标识规范</title>\n<style>\n" + "\n".join(css) + "\n</style></head><body>\n")
    return head + imgs + "\n</body></html>\n"


def run_edge(args, expect: Path, timeout=180):
    """调用无头 Edge 并确认产物落盘（Edge 退出码不可靠，以文件为准）。"""
    import time
    if expect.exists():
        expect.unlink()
    subprocess.run([EDGE] + args, capture_output=True, timeout=timeout)
    for _ in range(40):
        if expect.exists() and expect.stat().st_size > 0:
            return
        time.sleep(0.25)
    raise SystemExit("Edge 未生成输出：%s" % (expect,))


def render_pdf(out_dir: Path):
    html = out_dir / "spec" / "spec-page.html"
    pdf = out_dir / "spec" / "2714-co-branding-spec.pdf"
    run_edge(["--headless=new", "--disable-gpu", "--no-pdf-header-footer",
              "--print-to-pdf=" + str(pdf), html.as_uri()], pdf)
    return pdf


def render_png(svg_path: Path, png_path: Path, scale=2):
    html = svg_path.with_suffix(".shot.html")
    html.write_text(
        "<!doctype html><meta charset=\"utf-8\"><style>html,body{margin:0;padding:0;background:#fff}"
        "img{display:block}</style><img src=\"%s\" style=\"width:%dpx\">" % (svg_path.name, 990),
        encoding="utf-8")
    run_edge(["--headless=new", "--disable-gpu", "--force-device-scale-factor=" + str(scale),
              "--window-size=1000,700", "--screenshot=" + str(png_path), html.as_uri()], png_path)
    html.unlink()


# ------------------------------------------------------------ main
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="生成到临时目录并与已提交产物比对")
    ap.add_argument("--no-pdf", action="store_true")
    args = ap.parse_args(argv)

    ctx = Ctx()
    target = Path(tempfile.mkdtemp(prefix="spec2714-")) if args.check else ROOT
    pages = build_pages(ctx)
    figures = build_figures(ctx)
    write_tree(target, pages, figures, ctx.report, plugin_data(ctx))
    build_plugin(ctx, target)
    (target / "spec").mkdir(parents=True, exist_ok=True)
    (target / "spec" / "spec-page.html").write_text(build_html(pages), encoding="utf-8")

    if not args.no_pdf:
        render_pdf(target)

    if args.check:
        diffs = []
        for rel in ["data/visual-height-report.json", "figma/plugin-data.json", "figma/code.js",
                    "spec/spec-page.html"]:
            a, b = (ROOT / rel), (target / rel)
            if not a.exists():
                diffs.append(rel + " (仓库缺少该文件)")
            elif a.read_bytes() != b.read_bytes():
                diffs.append(rel)
        for pid in pages:
            rel = "spec/svg/pages/%s.svg" % pid
            if not (ROOT / rel).exists() or (ROOT / rel).read_bytes() != (target / rel).read_bytes():
                diffs.append(rel)
        for name in figures:
            rel = "spec/svg/figures/%s.svg" % name
            if not (ROOT / rel).exists() or (ROOT / rel).read_bytes() != (target / rel).read_bytes():
                diffs.append(rel)
        shutil.rmtree(target, ignore_errors=True)
        if diffs:
            print("产物与源码不一致（共 %d 处）：" % len(diffs))
            for d in diffs[:30]:
                print("  -", d)
            return 1
        print("复跑一致：%d 页 + %d 张图 + 数据/插件文件逐字节相同" % (len(pages), len(figures)))
        return 0

    print("页面 %d 页 → %s" % (len(pages), (target / "spec" / "svg" / "pages")))
    print("规范图 %d 张" % len(figures))
    pdf = target / "spec" / "2714-co-branding-spec.pdf"
    if pdf.exists():
        print("PDF %.1f KB → %s" % (pdf.stat().st_size / 1024, pdf))
    return 0


if __name__ == "__main__":
    sys.exit(main())
