// S2-BRAND-004 联合标识规范 · Figma 生成插件（本地运行，无网络请求）
// 数据包由 tools/build.py 从 data/brand-spec.json 与 data/placeholder-logos.json 内联注入。
const DATA = /*__SPEC_DATA__*/null;

const SPEC = DATA.spec;
const PAL = SPEC.color;
const H = SPEC.meta.baseHeight;              // 平台标志视觉高度 64
const X = SPEC.meta.x;                       // 1X = H/2 = 32
const LK = SPEC.lockups;
const LOGOS = {};
DATA.logos.forEach(function (l) { LOGOS[l.id] = l; });
const ORDER = DATA.logos.filter(function (l) { return l.id !== "platform"; }).map(function (l) { return l.id; });
const PLATFORM = DATA.platformId;

let FR = { family: "Inter", style: "Regular" };
let FM = { family: "Inter", style: "Medium" };
let FB = { family: "Inter", style: "Bold" };
let HAS_CN = false;

function rgb(hex) {
  const h = hex.replace("#", "");
  return { r: parseInt(h.slice(0, 2), 16) / 255, g: parseInt(h.slice(2, 4), 16) / 255, b: parseInt(h.slice(4, 6), 16) / 255 };
}
function paint(hex) { return [{ type: "SOLID", color: rgb(hex) }]; }

function frame(parent, name, x, y, w, h, fill) {
  const f = figma.createFrame();
  f.name = name;
  f.resize(Math.max(w, 1), Math.max(h, 1));
  f.x = x; f.y = y;
  f.fills = fill ? paint(fill) : [];
  f.clipsContent = false;
  parent.appendChild(f);
  return f;
}
function rect(parent, x, y, w, h, fill, stroke, dash) {
  const r = figma.createRectangle();
  r.resize(Math.max(w, 0.5), Math.max(h, 0.5));
  r.x = x; r.y = y;
  r.fills = fill ? paint(fill) : [];
  if (stroke) {
    r.strokes = paint(stroke);
    r.strokeWeight = 1;
    if (dash) r.dashPattern = dash;
  }
  parent.appendChild(r);
  return r;
}
function text(parent, x, yBase, str, size, color, weight, anchor) {
  if (!str) return null;
  const t = figma.createText();
  t.fontName = weight && weight >= 600 ? FB : (weight && weight >= 500 ? FM : FR);
  t.characters = str;
  t.fontSize = size;
  t.fills = paint(color || PAL.ink900);
  t.lineHeight = { unit: "PIXELS", value: Math.round(size * 1.25) };
  t.letterSpacing = { value: 0, unit: "PIXELS" };
  parent.appendChild(t);
  if (anchor === "center") t.x = x - t.width / 2;
  else if (anchor === "end") t.x = x - t.width;
  else t.x = x;
  t.y = yBase - size * 0.86;
  return t;
}
function hDim(parent, x1, x2, y, label, color) {
  color = color || PAL.brand600;
  rect(parent, x1, y, Math.max(x2 - x1, 1), 1, color);
  rect(parent, x1, y - 4, 1, 8, color);
  rect(parent, x2, y - 4, 1, 8, color);
  if (label) text(parent, (x1 + x2) / 2, y - 5, label, 8, color, 500, "center");
}
function vDim(parent, y1, y2, x, label, color, side) {
  color = color || PAL.brand600;
  rect(parent, x, y1, 1, Math.max(y2 - y1, 1), color);
  rect(parent, x - 4, y1, 8, 1, color);
  rect(parent, x - 4, y2, 8, 1, color);
  if (label) text(parent, side === "left" ? x - 6 : x + 6, (y1 + y2) / 2 + 3, label, 8, color, 500, side === "left" ? "end" : "start");
}
function dh(id, ratio) {
  const l = LOGOS[id];
  return H * (l.id === PLATFORM ? 1 : l.scale) * (ratio === undefined ? 1 : ratio);
}

// 画一个占位标志：矢量本体来自数据包，字标用文本节点重建，高度即视觉高度
function logo(parent, id, height, x, y) {
  const lg = LOGOS[id];
  const k = height / 100;
  const g = figma.createNodeFromSvg(lg.markSvg);
  parent.appendChild(g);
  try { g.rescale(k); } catch (e) { g.resize(lg.markW * 100 * k, 100 * k); }
  g.x = x; g.y = y;
  const markW = lg.markW * height;
  const nameSize = lg.nameRatio * height;
  const latinSize = lg.latinRatio * height;
  const tx = x + markW + lg.gapRatio * height;
  const nameBaseline = y + height / 2 + nameSize * 0.30;
  text(parent, tx, nameBaseline, lg.name, nameSize, PAL.ink900, lg.weight);
  if (latinSize >= 4.5) {
    text(parent, tx, nameBaseline + nameSize * 0.30 + latinSize * 0.95, lg.latin, latinSize, PAL.ink900, 500);
  }
  return { w: lg.width * height, h: height, markW: markW };
}

function sectionTitle(parent, x, y, title, sub) {
  rect(parent, x, y - 11, 3, 12, PAL.brand600);
  text(parent, x + 10, y, title, 12, PAL.ink900, 600);
  if (sub) text(parent, x + 12 + title.length * 13, y, sub, 9, PAL.ink500, 400);
}

// ---------------------------------------------------------------- 四种并列
function lockupHorizontal(parent, ox, oy, partner) {
  const cfg = LK.horizontal;
  const yc = oy + H / 2;
  const p = logo(parent, PLATFORM, H, ox, yc - H / 2);
  const qh = dh(partner);
  const qx = ox + p.w + cfg.gapX * X;
  const q = logo(parent, partner, qh, qx, yc - qh / 2);
  const divH = H * cfg.dividerHeightRatio;
  rect(parent, ox + p.w + cfg.gapX * X / 2, yc - divH / 2, cfg.dividerWidthPx, divH, PAL.line200);
  const cs = SPEC.guardrails.clearSpaceX * X;
  rect(parent, ox - cs, yc - H / 2 - cs, p.w + cfg.gapX * X + q.w + 2 * cs, H + 2 * cs, null, PAL.line200, [5, 5]);
  vDim(parent, yc - H / 2, yc + H / 2, ox - 22, "H = " + H, PAL.brand600, "left");
  hDim(parent, ox + p.w, qx, yc + H / 2 + 34, "1X = " + X);
  vDim(parent, yc - divH / 2, yc + divH / 2, ox + p.w + cfg.gapX * X + 14, "0.75H", PAL.brand600, "right");
  text(parent, ox - cs, yc + H / 2 + cs + 12, "安全边距 " + SPEC.guardrails.clearSpaceX + "X（四周等距）", 8, PAL.ink500, 400);
  return { w: p.w + cfg.gapX * X + q.w, h: H };
}

function lockupVertical(parent, ox, oy) {
  const cfg = LK.vertical;
  const p = logo(parent, PLATFORM, H, ox, oy);
  const gap = cfg.gapX * X;
  const qh = dh(ORDER[2]);
  const qy = oy + H + gap;
  const q = logo(parent, ORDER[2], qh, ox, qy);
  const divW = p.w * cfg.dividerWidthRatio;
  rect(parent, ox, oy + H + gap / 2, divW, cfg.dividerWidthPx, PAL.line200);
  vDim(parent, oy, oy + H, ox - 22, "H = " + H, PAL.brand600, "left");
  vDim(parent, oy + H, qy, ox - 22, "0.75X", PAL.brand600, "left");
  text(parent, ox + divW + 10, oy + H + gap / 2 - 4, "分隔线 1px · 宽 0.5 × 平台标志宽", 8, PAL.ink500, 400);
  return { w: Math.max(p.w, q.w), h: H + gap + qh };
}

function lockupCobrand(parent, ox, oy) {
  const cfg = LK.cobrand;
  const yc = oy + H / 2;
  const p = logo(parent, PLATFORM, H, ox, yc - H / 2);
  const gap = cfg.gapEachSideX * X;
  const signSize = H * cfg.signHeightRatio;
  const signX = ox + p.w + gap;
  text(parent, signX + signSize * 0.5, yc + signSize * 0.36, "×", signSize, PAL.ink500, 400, "center");
  const signW = signSize * 0.72;
  const qx = signX + signW + gap;
  const qh = dh(ORDER[1]);
  const q = logo(parent, ORDER[1], qh, qx, yc - qh / 2);
  hDim(parent, ox + p.w, signX, yc + H / 2 + 34, "0.75X");
  hDim(parent, signX + signW, qx, yc + H / 2 + 34, "0.75X");
  vDim(parent, yc - signSize / 2, yc + signSize / 2, signX - 8, "0.5H", PAL.brand600, "left");
  return { w: qx + q.w - ox, h: H };
}

function lockupTier(parent, ox, oy) {
  const cfg = LK.tier;
  const rows = { host: [PLATFORM, ORDER[0]], cohost: [ORDER[2], ORDER[3], ORDER[4]], supporter: [ORDER[5], ORDER[6], ORDER[7]] };
  const labelW = cfg.labelWidthPx;
  let y = oy, maxW = 0;
  cfg.tiers.forEach(function (tier) {
    const ids = rows[tier.key];
    const rowH = H * tier.heightRatio;
    let x = ox + labelW + cfg.labelGapX * X;
    text(parent, ox, y + rowH / 2 + 4, tier.label, 10, PAL.ink500, 500);
    ids.forEach(function (id, i) {
      const h = dh(id, tier.heightRatio);
      const g = logo(parent, id, h, x, y + (rowH - h) / 2);
      x += g.w + (i < ids.length - 1 ? cfg.itemGapX * X : 0);
    });
    vDim(parent, y, y + rowH, x + 14, tier.heightRatio + "H", PAL.brand600, "right");
    maxW = Math.max(maxW, x - ox);
    y += rowH + tier.gapAfterX * X;
  });
  return { w: maxW, h: y - oy - cfg.tiers[cfg.tiers.length - 1].gapAfterX * X };
}

// ---------------------------------------------------------------- 视觉等高 5 步
function card(parent, x, y, n, title) {
  const f = frame(parent, "步骤 " + n + " " + title, x, y, 300, 250, PAL.surface000);
  f.strokes = paint(PAL.line200);
  f.strokeWeight = 1;
  const c = figma.createEllipse();
  c.resize(24, 24); c.x = 14; c.y = 16; c.fills = paint(PAL.ink900);
  f.appendChild(c);
  text(f, 26, 34, String(n), 10, "#FFFFFF", 600, "center");
  text(f, 46, 34, title, 11, PAL.ink900, 600);
  return f;
}

function pageHeight(parent) {
  const f = frame(parent, "视觉等高五步", 0, 560, 1000, 300, "#FFFFFF");
  const cols = [0, 330, 660];
  const rows = [0, 300];
  // 01 量外框
  let c = card(f, cols[0], rows[0], 1, "量外框");
  const g1 = logo(c, ORDER[0], 46, 34, 70);
  rect(c, 30, 66, g1.w + 8, 54, null, PAL.brand600, [4, 3]);
  hDim(c, 30, 30 + g1.w + 8, 140, "w0");
  text(c, 16, 210, "有效框 = 裁掉透明留白后的外框；记下 w0 / h0 / ρ0。", 8, PAL.ink700, 400);
  // 02 辅助框
  c = card(f, cols[1], rows[0], 2, "建等高辅助框");
  logo(c, PLATFORM, 48, 40, 66);
  [66, 90, 114].forEach(function (yy) { rect(c, 24, yy, 220, 1, PAL.brand600); });
  text(c, 16, 210, "三条参考线（上 / 中 / 下）+ 3H 宽度边界，先入带再缩放。", 8, PAL.ink700, 400);
  // 03 面积
  c = card(f, cols[2], rows[0], 3, "算可见图形面积");
  logo(c, ORDER[12], 44, 34, 64);
  text(c, 34, 210, "二值化网格统计墨迹像素：A = Σ 墨迹像素。", 8, PAL.ink700, 400);
  text(c, 34, 226, "平台标志 A平台 为唯一基准面积。", 8, PAL.ink500, 400);
  // 04 求系数
  c = card(f, cols[0], rows[1], 4, "求缩放系数");
  text(c, 16, 66, "s = √(A目标 / A标志)", 9, PAL.ink900, 600);
  text(c, 16, 82, "A目标 = 0.95 × A平台，s 限幅 0.80–1.15", 8, PAL.ink700, 400);
  [ORDER[6], ORDER[0], ORDER[16]].forEach(function (id, i) {
    const g = logo(c, id, 26, 16 + i * 96, 130);
    text(c, 16 + i * 96, 178, "h = " + dh(id).toFixed(1), 7.5, PAL.ink700, 500);
    text(c, 16 + i * 96, 190, "s = " + LOGOS[id].scale.toFixed(2), 7.5, PAL.brand600, 500);
  });
  // 05 光学复核
  c = card(f, cols[1], rows[1], 5, "光学复核");
  ["l01", "l03", "l05", "l13", "l16", "l18"].forEach(function (id, i) {
    logo(c, id, 16, 16 + (i % 3) * 92, 60 + Math.floor(i / 3) * 40);
  });
  text(c, 16, 160, "缩到 16px 复看：笔画粘连或不可辨即退回第 3 步。", 8, PAL.ink700, 400);
  text(c, 16, 176, "圆形 / 菱形 +4% 视觉面积补偿；纯字标下移 1–2px。", 8, PAL.ink700, 400);
  // 参数卡
  const p = frame(f, "参数", cols[2], rows[1], 300, 250, PAL.surface050);
  text(p, 18, 32, "参数与实测范围", 11, PAL.ink900, 600);
  const rowsSpec = [["平台基准面积 A平台", "0.52H²"], ["目标密度", "0.95 × A平台"], ["限幅区间", "0.80 – 1.15"],
                    ["显示高度区间", "55.5 – 71.6px"], ["触限幅个数", "0 / 18"], ["复核容差", "±3%"]];
  rowsSpec.forEach(function (r, i) {
    text(p, 18, 62 + i * 26, r[0], 8.5, PAL.ink500, 400);
    text(p, 282, 62 + i * 26, r[1], 9, PAL.ink900, 500, "end");
    rect(p, 18, 68 + i * 26, 264, 0.6, PAL.line200);
  });
  text(p, 18, 232, "完整实测表：data/visual-height-report.json", 7.5, PAL.ink500, 400);
  return f;
}
// ---------------------------------------------------------------- 标志墙组件
function cellComponent(w, h, pad, idx) {
  const c = figma.createComponent();
  c.name = "Cell/" + w + "×" + h;
  c.resize(w, h);
  c.fills = paint(PAL.surface000);
  c.strokes = paint("#DFE5EF");
  c.strokeWeight = 1;
  c.x = 0 + idx * 20; c.y = 1800;
  const slot = figma.createRectangle();
  slot.name = "slot";
  slot.resize(w - 2 * pad, h - 2 * pad);
  slot.x = pad; slot.y = pad;
  slot.fills = [];
  slot.strokes = paint(PAL.line200);
  slot.strokeWeight = 1;
  slot.dashPattern = [4, 4];
  c.appendChild(slot);
  const t = text(c, w / 2, h / 2 + 4, "标志", Math.max(9, h * 0.09), PAL.ink500, 500, "center");
  t.name = "slot-label";
  return c;
}

function wallComponent(ws, cell, x, y) {
  const W = ws.cols * ws.cellW + (ws.cols - 1) * ws.gutter;
  const HH = ws.rows * ws.cellH + (ws.rows - 1) * ws.gutter;
  const c = figma.createComponent();
  c.name = "Wall/" + ws.count + " 格（" + ws.cols + "×" + ws.rows + "）";
  c.resize(W, HH);
  c.fills = paint(PAL.surface050);
  c.x = x; c.y = y;
  let i = 0;
  for (let r = 0; r < ws.rows; r++) {
    for (let col = 0; col < ws.cols; col++) {
      const inst = cell.createInstance();
      c.appendChild(inst);
      inst.name = "Cell " + (i + 1);
      inst.x = col * (ws.cellW + ws.gutter);
      inst.y = r * (ws.cellH + ws.gutter);
      const lab = inst.findOne(function (n) { return n.name === "slot-label"; });
      if (lab) lab.characters = i < ORDER.length ? LOGOS[ORDER[i]].name : "空位";
      i++;
    }
  }
  return c;
}

// 真实填充示例（用占位标志本体，证明模板装得下内容且不改变格位）
function wallFilled(parent, count, ox, oy, ids) {
  const ws = SPEC.walls.filter(function (w) { return w.count === count; })[0];
  const W = ws.cols * ws.cellW + (ws.cols - 1) * ws.gutter;
  const HH = ws.rows * ws.cellH + (ws.rows - 1) * ws.gutter;
  const f = frame(parent, "标志墙 / " + count + " 填充示例", ox, oy, W, HH, PAL.surface050);
  let i = 0;
  for (let r = 0; r < ws.rows; r++) {
    for (let col = 0; col < ws.cols; col++) {
      const cx = col * (ws.cellW + ws.gutter);
      const cy = r * (ws.cellH + ws.gutter);
      rect(f, cx, cy, ws.cellW, ws.cellH, PAL.surface000, "#DFE5EF");
      const id = ids[i];
      if (id) {
        const maxH = ws.cellH * ws.maxLogoRatio;
        const maxW = ws.cellW - 2 * ws.padding;
        let hh = dh(id);
        let ww = LOGOS[id].width * hh;
        const k = Math.min(maxH / hh, maxW / ww);
        hh *= k; ww *= k;
        logo(f, id, hh, cx + (ws.cellW - ww) / 2, cy + (ws.cellH - hh) / 2);
      }
      i++;
    }
  }
  return f;
}

// ---------------------------------------------------------------- 不规范处理
function pageNonCompliant(parent, ox, oy) {
  const f = frame(parent, "不规范标志处理流程", ox, oy, 1060, 480, "#FFFFFF");
  const trig = SPEC.nonCompliant.triggers;
  trig.forEach(function (t, i) {
    const c = frame(f, "触发条件 " + (i + 1), i * 350, 0, 330, 130, PAL.surface000);
    c.strokes = paint(PAL.line200); c.strokeWeight = 1;
    rect(c, 16, 20, 3, 14, PAL.brand600);
    text(c, 26, 32, t.label, 11, PAL.ink900, 600);
    text(c, 16, 58, "判定：" + t.rule, 8, PAL.ink700, 400);
    text(c, 16, 78, "处理：" + t.handling, 8, PAL.ink700, 400);
  });
  SPEC.nonCompliant.flow.forEach(function (st, i) {
    const bx = i * 210;
    const c = frame(f, "流程 " + st.n + " " + st.title, bx, 156, 190, 96, PAL.surface050);
    const dot = figma.createEllipse();
    dot.resize(20, 20); dot.x = 12; dot.y = 12; dot.fills = paint(PAL.ink900);
    c.appendChild(dot);
    text(c, 22, 26, String(st.n), 9, "#FFFFFF", 600, "center");
    text(c, 38, 26, st.title, 10, PAL.ink900, 600);
    text(c, 12, 52, "执行：" + st.actor, 8, PAL.ink500, 400);
    text(c, 12, 68, st.detail.slice(0, 22), 7.5, PAL.ink700, 400);
    text(c, 12, 80, st.detail.slice(22, 48), 7.5, PAL.ink700, 400);
  });
  text(f, 0, 288, "修复不达标时的替代阶梯（逐级下降，不得跳级、不得自绘对方标志）", 10, PAL.ink900, 600);
  SPEC.nonCompliant.fallbackLadder.forEach(function (fd, i) {
    const y = 304 + i * 42;
    rect(f, 0, y, 700, 36, PAL.surface000, "#E7EBF2");
    text(f, 10, y + 22, String(fd.n), 9, PAL.brand600, 600);
    text(f, 30, y + 22, fd.label, 9.5, PAL.ink900, 500);
    text(f, 150, y + 22, fd.detail, 8, PAL.ink700, 400);
  });
  return f;
}

// ---------------------------------------------------------------- 清单
function pageInventory(parent, ox, oy) {
  const rows = DATA.report.rows;
  const f = frame(parent, "占位标志清单", ox, oy, 1060, 60 + rows.length * 22 + 60, "#FFFFFF");
  const heads = ["#", "中文名称", "英文名", "类型", "图形", "ρ", "h", "s", "限幅"];
  const colx = [0, 40, 160, 268, 330, 430, 520, 600, 690];
  heads.forEach(function (hd, i) { text(f, colx[i], 14, hd, 8, PAL.ink500, 500); });
  rect(f, 0, 20, f.width, 1, PAL.line200);
  rows.forEach(function (r, i) {
    const y = 40 + i * 22;
    const lg = LOGOS[r.id];
    if (i % 2 === 0) rect(f, -6, y - 13, f.width + 12, 22, PAL.surface050);
    const cells = ["0" + (i + 1), lg.name, lg.latin, lg.kind, lg.shape,
                   r.density.toFixed(3), r.displayHeight.toFixed(1) + "px", r.scale.toFixed(3), r.clamped ? "是" : "否"];
    cells.forEach(function (v, j) { text(f, colx[j], y, String(v), j === 1 ? 9 : 8, j === 1 ? PAL.ink900 : PAL.ink700, j === 1 ? 500 : 400); });
  });
  return f;
}

// ---------------------------------------------------------------- 入口
async function pickFonts() {
  const cands = [
    { r: { family: "Noto Sans SC", style: "Regular" }, m: { family: "Noto Sans SC", style: "Medium" }, b: { family: "Noto Sans SC", style: "Bold" } },
    { r: { family: "Source Han Sans CN", style: "Normal" }, m: { family: "Source Han Sans CN", style: "Medium" }, b: { family: "Source Han Sans CN", style: "Bold" } },
    { r: { family: "Microsoft YaHei", style: "Regular" }, m: { family: "Microsoft YaHei", style: "Bold" }, b: { family: "Microsoft YaHei", style: "Bold" } },
    { r: { family: "Inter", style: "Regular" }, m: { family: "Inter", style: "Medium" }, b: { family: "Inter", style: "Bold" } }
  ];
  for (let i = 0; i < cands.length; i++) {
    const c = cands[i];
    try {
      await figma.loadFontAsync(c.r);
      await figma.loadFontAsync(c.m);
      await figma.loadFontAsync(c.b);
      FR = c.r; FM = c.m; FB = c.b;
      HAS_CN = c.r.family !== "Inter";
      return c.r.family;
    } catch (e) { /* 继续尝试下一个字体 */ }
  }
  throw new Error("本机没有可用字体");
}

async function main() {
  const fontName = await pickFonts();
  // dynamic-page：必须用 setCurrentPageAsync；重复运行先清空同名页，保证幂等
  let page = figma.root.children.filter(function (p) { return p.name === "04 联合标识"; })[0];
  if (!page) {
    page = figma.createPage();
    page.name = "04 联合标识";
  }
  await figma.setCurrentPageAsync(page);
  page.children.slice().forEach(function (n) { n.remove(); });
  try { page.backgrounds = paint("#FFFFFF"); } catch (e) {}

  text(page, 0, 48, "04 联合标识", 34, PAL.ink900, 600);
  text(page, 0, 82, "并列规则与合作方标志墙模板 · S2-BRAND-004 · v1.0.0", 12, PAL.ink700, 400);
  text(page, 0, 102, "H = " + H + "px，1X = H/2 = " + X + "px；所有间距一律写成 X 的倍数。字体：" + fontName + "。", 9, PAL.ink500, 400);
  rect(page, 0, 118, 1500, 1, PAL.line200);

  // A / B / C / D
  sectionTitle(page, 0, 152, "A 横向并列（中间竖分隔线）", "间距 1X = " + X + "px");
  lockupHorizontal(page, 40, 190, ORDER[0]);
  sectionTitle(page, 0, 396, "B 上下排列（中间横分隔线）", "行距 0.75X = 24px");
  lockupVertical(page, 40, 430);
  sectionTitle(page, 720, 152, "C 「×」联名", "× 高 0.5H，两侧各 0.75X");
  lockupCobrand(page, 760, 190);
  sectionTitle(page, 720, 396, "D 主办 / 协办 / 支持 三级", "高度比 1 : 0.75 : 0.625");
  lockupTier(page, 730, 430);

  // 视觉等高五步
  pageHeight(page);

  // 标志墙组件
  text(page, 0, 940, "标志墙组件（3 / 6 / 12 / 24 格）：单元格为嵌套组件实例，只换实例内容，网格参数不变。", 11, PAL.ink900, 600);
  const cells = {};
  SPEC.walls.forEach(function (ws, i) {
    const key = ws.cellW + "x" + ws.cellH;
    if (!cells[key]) cells[key] = cellComponent(ws.cellW, ws.cellH, ws.padding, i);
  });
  SPEC.walls.forEach(function (ws, i) {
    const cell = cells[ws.cellW + "x" + ws.cellH];
    const c = wallComponent(ws, cell, 40 + i * 300, 1780 + (i % 2) * 220);
    text(page, 40 + i * 300, 1760 + (i % 2) * 220, "Wall/" + ws.count + " · " + ws.cols + "×" + ws.rows + " · 单元 " + ws.cellW + "×" + ws.cellH, 8, PAL.ink500, 500);
  });

  // 填充示例
  wallFilled(page, 3, 40, 1000, ORDER.slice(0, 3));
  text(page, 40, 990, "填充示例 / 3：换入 3 个占位标志，单元格位置与尺寸不变。", 8.5, PAL.ink700, 400);
  wallFilled(page, 6, 40, 1230, ORDER.slice(0, 6));
  text(page, 40, 1220, "填充示例 / 6：三列两行，与 3 格共用同一单元格尺寸。", 8.5, PAL.ink700, 400);
  wallFilled(page, 12, 640, 1000, ORDER.slice(0, 12));
  text(page, 640, 990, "填充示例 / 12：4 列 3 行，240×120，内边距 20。", 8.5, PAL.ink700, 400);

  // 替换前后（3 格）
  wallFilled(page, 3, 40, 1520, ORDER.slice(3, 6));
  text(page, 40, 1510, "替换后 / 3：只换内容，格位与内边距完全一致。", 8.5, PAL.ink700, 400);

  // 处理流程 + 清单
  pageNonCompliant(page, 0, 2050);
  pageInventory(page, 0, 2600);

  figma.viewport.scrollAndZoomIntoView([page]);
  figma.notify("已生成页面「04 联合标识」：4 种并列 + 视觉等高 5 步 + 4 个标志墙组件 + 处理流程 + 18 行清单");
  figma.closePlugin();
}

main().catch(function (err) {
  figma.notify("生成失败：" + (err && err.message ? err.message : String(err)), { error: true, timeout: 15000 });
  figma.closePlugin();
});
