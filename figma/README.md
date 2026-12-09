# Figma 插件（本地运行）

```
figma/
  manifest.json     # 插件清单：main=code.js，不联网
  code.js           # 构建产物：源码 + 内联数据，直接导入运行
  src/plugin.js     # 源码模板，DATA 处为 /*__SPEC_DATA__*/ 占位符
  plugin-data.json  # 内联进 code.js 的那份数据，便于核对
  2714-co-branding.fig  # Figma 源文件（本插件在 Figma 里生成页面后 Save local copy 导出）
  swap-demo/        # AC2 组件实例级替换取证插件（manifest.json + code.js）
```

## 已交付的 Figma 文件（返修轮 1）

| 项 | 值 |
| --- | --- |
| 在线文件 | https://www.figma.com/design/7BZ1QOkJCp4lqFZsTN1agh/2714-Co-branding-Spec-Builder （Anyone with the link → **can view**，匿名可看） |
| 页内定位 | 页面「04 联合标识」，页面 node-id `1:2` |
| 源文件 | `figma/2714-co-branding.fig`，372,424 B，sha256 `028b3b567e2ec7280a125debbe8b6dba913e74e8d40fd7b8cb6099bc726a0322` |
| 匿名验证 | `out/evidence/figma/figma-anon-verify.txt`（oEmbed HTTP 200 + 标题 / key）、`oembed.json` |
| 实例级替换截图 | `out/evidence/figma/swap-{3,12}-{before,after}.png`，说明见 `out/evidence/figma/README.md` |

生成方式：本机 Figma 桌面版新建 design file（`2714 Co-branding Spec Builder`）→ 运行本插件 → `Share → Anyone with the link → can view` 取链接 → `File → Save local copy…` 导出 `.fig`。

## 导入步骤

1. Figma 桌面版或网页版 → 顶部菜单 `Plugins → Development → Import plugin from manifest…`。
2. 选择本目录的 `manifest.json`。
3. 在任意设计文件里运行 `Plugins → Development → 2714 Co-branding Spec Builder`。
4. 插件新建页面「04 联合标识」并写入全部规范图，完成后自动关闭并提示。

## 生成内容

- A 横向并列（中间 1px 竖分隔线，1X 净距，标注 H / 0.75H / 1X）
- B 上下排列（中间 1px 横线，行距 0.75X）
- C「×」联名（× 高 0.5H，两侧各 0.75X）
- D 主办 / 协办 / 支持三级（1 : 0.75 : 0.625，行间 1.5X / 1X）
- 视觉等高五步（量外框 → 辅助框 → 面积 → 求系数 → 光学复核）+ 参数卡
- 组件：`Cell/320×160`、`Wall/3`、`Wall/6`、`Wall/12`、`Wall/24`，以及 3/6/12 的填充示例与「替换后」对照
- 不规范标志处理：3 个触发条件 + 5 步流程 + 4 级替代阶梯
- 18 行占位标志清单（名称、英文名、类型、图形、ρ、h、s、是否触限幅）

## 实现要点

- 标志图形以 `figma.createNodeFromSvg()` 载入（数据包里的 `markSvg` 是 0..100 高度的图形本体），再 `rescale(h/100)`，因此矢量边缘与 PDF 同源。
- 中英文字标用文本节点重建（中文字号 0.44h、英文字号 0.125h、图形间距 0.18h），文字可编辑、可改字重。
- 字体按 Noto Sans SC → Source Han Sans CN → Microsoft YaHei → Inter 依次回退。
- 标志墙是嵌套组件：`Wall/*` 内部是 `Cell/*` 实例，实例的 `slot-label` 被逐个覆盖成占位名称，证明「换内容不换网格」。
- 插件不访问网络（`manifest.json` 的 `networkAccess.allowedDomains` 为 `none`），无外部依赖。

## 重新生成

```powershell
python tools/build.py   # 重新内联数据，覆盖 code.js
node --check figma/code.js
```

## 本机环境（v1 的结论已作废）

v1 曾把这个插件写成「本机无法交付 Figma」的替代方案，理由是「键盘输入送不进画布」。返修轮 1 复核后确认该判断有误：键确实能送达，是**中文输入法**吃掉了空格和字母（键入 `2714 Co-branding Spec Builder` 会掉成 `Co-brandingSpecBuilder`，且会弹出候选窗）。改用剪贴板粘贴（`Set-Clipboard` + `Ctrl+V`）后输入完全正常，配合 `Ctrl+/` Quick Actions 即可运行插件；本机 Figma 桌面版（`%LOCALAPPDATA%\Figma\Figma.exe`，app-126.12.8，已登录）成功生成了页面并导出了 `.fig`。

同时修掉一个真实缺陷：插件在 `documentAccess: "dynamic-page"` 下用 `figma.currentPage = page` 会直接抛错——

```
生成失败：in set_current_page: Cannot call with documentAccess: dynamic-page. Use figma.setCurrentPageAsync instead.
```

`src/plugin.js` 已改为「按名查页 → 没有才 `createPage` → `await figma.setCurrentPageAsync(page)` → 清空子节点」的幂等写法，`code.js` 由 `python tools/build.py` 重新内联生成（`node --check` 通过）。
