// 2714 AC2 取证插件 v2：放置 Wall/N 的两个真实组件实例，对「替换后」实例内的 Cell 实例做文本覆写。
const MODE = "12a"; // 3b / 3a / 12b / 12a
const NAMES = ["示例科技","示例资本","星桥数据","蓝湾实业","云杉咨询","拓远物流","明澜传媒","恒穗农业","北辰医疗","澄合教育","屿见文旅","森野食品","拓朴能源","汇川智造","青禾生物","有余金融","白鹭设计","三川零售"];
const F = { family: "Inter", style: "Regular" };

async function loadFonts(node) {
  const texts = node.findAll ? node.findAll(function (n) { return n.type === "TEXT"; }) : [];
  for (const t of texts) { try { await figma.loadFontAsync(t.fontName); } catch (e) {} }
}

(async function () {
  const page = figma.root.children.filter(function (p) { return p.name === "04 联合标识"; })[0];
  if (!page) { figma.closePlugin("找不到页面"); return; }
  await figma.setCurrentPageAsync(page);
  try { await figma.loadFontAsync(F); } catch (e) {}
  const count = MODE.indexOf("12") === 0 ? 12 : 3;
  const spec = { 3: { w: 320, h: 160, pad: 24, gut: 16, cols: 3, rows: 1 }, 12: { w: 240, h: 120, pad: 20, gut: 12, cols: 4, rows: 3 } }[count];
  const tag = "AC2 Wall" + count;
  const yBase = count === 3 ? 3330 : 5000;
  const comp = page.findOne(function (n) { return n.type === "COMPONENT" && n.name.indexOf("Wall/" + count) === 0; });
  if (!comp) { figma.closePlugin("找不到组件 Wall/" + count); return; }
  const cellComp = page.findOne(function (n) { return n.type === "COMPONENT" && n.name.indexOf("Cell/" + spec.w + "×" + spec.h) === 0; });

  let before = page.findOne(function (n) { return n.name === tag + " 实例-替换前"; });
  let after = page.findOne(function (n) { return n.name === tag + " 实例-替换后"; });
  if (!before) { before = comp.createInstance(); before.name = tag + " 实例-替换前"; }
  if (!after) { after = before.clone(); after.name = tag + " 实例-替换后"; }
  before.x = 0; before.y = yBase;
  after.x = 1100; after.y = yBase;

  await loadFonts(before);
  await loadFonts(after);
  const labels = after.findAll(function (n) { return n.name === "slot-label"; });
  let i = 0;
  for (const t of labels) {
    const nm = NAMES[(i + 9) % NAMES.length];
    if (t.characters !== nm) t.characters = nm;
    i++;
  }

  function cap(name, x, y, size, str) {
    let t = page.findOne(function (n) { return n.name === name; });
    if (!t) { t = figma.createText(); page.appendChild(t); t.name = name; }
    t.fontName = F; t.fontSize = size; t.x = x; t.y = y; t.characters = str;
    return t;
  }
  const W = spec.cols * spec.w + (spec.cols - 1) * spec.gut;
  cap(tag + " 取证说明", 0, yBase - 150, 22,
    "AC2 组件实例替换取证 · Wall/" + count + "（" + spec.cols + "×" + spec.rows + "，单元格 " + spec.w + "×" + spec.h + "，内边距 " + spec.pad + "，间距 " + spec.gut + "，组件 ID " + comp.id + "）\n" +
    "两侧是同一组件 Wall/" + count + " 的两个实例：替换前 " + before.id + "，替换后 " + after.id + "；右图只对实例内 Cell 实例（组件 " + (cellComp ? cellComp.id : "?") + "）的 slot-label 做文本覆写（override）。\n" +
    "单元格尺寸 / 内边距 / 间距 / 行列均为组件定义，两次实例完全一致；覆写后的文案来自同一份 18 个虚构占位清单。");
  cap(tag + " 标签-前", 0, yBase - 34, 18, "替换前 · 实例 " + before.id + "（内容：示例科技 / 示例资本 / 星桥数据 …）");
  cap(tag + " 标签-后", 1100, yBase - 34, 18, "替换后 · 实例 " + after.id + "（Cell 实例内 slot-label 已覆写）");

  const isAfter = MODE.slice(-1) === "a";
  const pick = isAfter ? (after.findOne(function (n) { return n.type === "INSTANCE" && n.name === "Cell 1"; }) || after) : before;
  page.selection = [pick];
  figma.viewport.center = { x: (1100 + W) / 2, y: yBase + (count === 3 ? -40 : 40) };
  figma.viewport.zoom = count === 3 ? 0.46 : 0.50;
  figma.closePlugin("AC2 " + MODE + " ok; comp=" + comp.id + " cell=" + (cellComp ? cellComp.id : "?") + " before=" + before.id + " after=" + after.id + " sel=" + pick.id);
})().catch(function (e) { figma.closePlugin("AC2 失败：" + (e && e.message ? e.message : String(e))); });