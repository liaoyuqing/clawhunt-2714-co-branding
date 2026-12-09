# Figma 交付与组件实例级替换取证（返修轮 1）

本目录回答退回意见里的两件事：① Figma 页面到底有没有交；② 标志墙换内容是「组件实例内容替换」还是「重新渲染的图」。

## 1. 在线 Figma 文件（匿名可看）

| 项 | 值 |
| --- | --- |
| 链接 | https://www.figma.com/design/7BZ1QOkJCp4lqFZsTN1agh/2714-Co-branding-Spec-Builder |
| 文件 key | `7BZ1QOkJCp4lqFZsTN1agh` |
| 文件标题 | `2714 Co-branding Spec Builder` |
| 页面 | `04 联合标识`（页面 node-id `1:2`） |
| 共享权限 | **Anyone with the link → can view**（只读，不含编辑权） |

匿名验证输出见 `figma-anon-verify.txt` 与 `oembed.json`（无 cookie、无 Authorization 头）：

- `GET https://www.figma.com/api/oembed?url=<编码后的链接>` → **HTTP 200**，返回 `title = 2714 Co-branding Spec Builder`、`key = 7BZ1QOkJCp4lqFZsTN1agh`、`provider_name = Figma`。
- `GET <链接>` 匿名 → **HTTP 200**（861 KB HTML），无登录跳转、无 403/404。

## 2. `.fig` 源文件

`figma/2714-co-branding.fig`（Figma Desktop → 菜单 `Save local copy…` 直接导出，非转换、非拼装）

- 大小：372,424 字节
- sha256：`028b3b567e2ec7280a125debbe8b6dba913e74e8d40fd7b8cb6099bc726a0322`
- 结构：ZIP（`PK\x03\x04`），内含 `canvas.fig`（363,691 B）、`thumbnail.png`、`meta.json`、`images/`
- 二进制校验：`canvas.fig` 头部为 `fig-kiwi`（Figma 原生 canvas 容器的固定签名），ZIP 目录完整可解
- 解包出的 `meta.json`：`file_name = 2714 Co-branding Spec Builder`、`exported_at = 2026-12-09T11:01:26.684Z`、`render_coordinates` 覆盖 2107×5358 的画布范围，见 `fig-extract/meta.json`
- 同一份解包缩略图 `fig-extract/thumbnail.png` 可按文件真实内容看到画布上的规范图与标志墙（157×400）
- 该文件自 Figma 导出后未做任何改写（`Copy-Item` 原样入库），sha256 与导出产物一致；Figma 打开 `.fig` 的入口是文件浏览器里的导入 / 拖入，文件本身即官方容器格式。

## 3. 组件实例级替换截图（AC2）

| 文件 | 内容 | 画面上可核对的点 |
| --- | --- | --- |
| `swap-3-before.png` | 3 格墙「替换前」实例被选中 | 右侧面板 `992×160`（= 3×320 + 2×16）、`From this file`（本地组件实例）；图层树 `AC2 Wall3 实例-替换前` 下挂着 `Cell 1..3` 三个实例；单元格内容：示例科技 / 示例资本 / 星桥数据 |
| `swap-3-after.png` | 3 格墙「替换后」实例里的 `Cell 1` 实例被选中 | 右侧面板 `320×160`（单元格组件尺寸）；图层树 `AC2 Wall3 实例-替换后 > Cell 1 > slot-label`（文本层显示为覆写色）；单元格内容已变为：澄合教育 / 屿见文旅 / 森野食品 |
| `swap-12-before.png` | 12 格墙「替换前」实例被选中 | 右侧面板 `996×384`（= 4×240 + 3×12 × 3×120 + 2×12）；图层树 `AC2 Wall12 实例-替换前` 下挂着 `Cell 1..12`；12 个单元格各有一家占位合作方 |
| `swap-12-after.png` | 12 格墙「替换后」实例里的 `Cell 1` 实例被选中 | 右侧面板 `240×120`；图层树 `AC2 Wall12 实例-替换后 > Cell 1 > slot-label`（覆写色）；12 格内容整体换成另一组占位名 |

**怎么证明是「实例内容替换」而不是重新画一张图：**

1. **同一个主组件、两个实例**。每张截图的对侧都能看到同一块墙的另一个实例，页面上的取证说明文字（截图正上方三行）直接印着：主组件 ID、两个实例的 node-id、单元格组件 ID。
2. **node-id 可回查**。在在线文件里选中节点，右侧面板底部或链接 `?node-id=<ID>` 可定位到同一对象：

   | 对象 | 类型 | node-id |
   | --- | --- | --- |
   | `Wall/3`（3×1） | COMPONENT | `1:289` |
   | `Cell/320×160` | COMPONENT | `1:280` |
   | 3 格替换前 / 替换后 | INSTANCE | `2:92` / `2:102` |
   | `Wall/12`（4×3） | COMPONENT | `1:320` |
   | `Cell/240×120` | COMPONENT | `1:283` |
   | 12 格替换前 / 替换后 | INSTANCE | `2:115` / `2:152` |

3. **改的只有文字覆写**。替换方式是对实例内部的 `slot-label` 文本节点做字符覆写（override），没有改尺寸、内边距、间距、行列；两次截图里同一实例的宽高读数完全一致（3 格都是 `992×160`，12 格都是 `996×384`），`Cell` 实例尺寸也都是 `320×160` / `240×120`。
4. **截图是原生画布截图**，不是 SVG/PNG 渲染链产物：同一张图里同时有 Figma 的图层树、右侧属性面板（Position / Layout / Fill / Stroke）、底部 `AC2 …ok` 插件提示条，时间戳与文件一致（2026-12-09 19:00 前后）。
5. **可复现**。`figma/swap-demo/` 是生成这四张截图的取证插件（`manifest.json` + `code.js`，MODE 常量切 `3b/3a/12b/12a`），它做的事就是「建实例 → clone → 覆写 slot-label → 摆到画布上 → 打印 ID」。原样再跑一次会得到同样的 node 结构与同样的读数。

## 4. 复现步骤（两分钟）

1. 打开在线文件（链接见上，匿名可看）。
2. 页面 `04 联合标识` 里搜索图层 `AC2 Wall3 实例-替换前` / `AC2 Wall12 实例-替换后`，对照表格里的 node-id。
3. 想自己重跑取证：`Plugins → Development → Import plugin from manifest…` 选 `figma/swap-demo/manifest.json`，运行后会在页面下方（`y = 3330` 与 `y = 5000`）摆出前 / 后两个实例并打印组件与实例 ID。