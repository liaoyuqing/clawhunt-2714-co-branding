# Figma 插件（本地运行）

```
figma/
  manifest.json     # 插件清单：main=code.js，不联网
  code.js           # 构建产物：源码 + 内联数据，直接导入运行
  src/plugin.js     # 源码模板，DATA 处为 /*__SPEC_DATA__*/ 占位符
  plugin-data.json  # 内联进 code.js 的那份数据，便于核对
```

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

## 本机环境边界（如实说明）

出单机装有 Figma 桌面版（`%LOCALAPPDATA%\Figma\Figma.exe`，已登录可打开历史文件），但本次交付会话的键盘输入无法送达 Figma 画布：`SetForegroundWindow` / `AppActivate` 返回成功，`SendKeys` 与 `keybd_event` 送出的按键只引起系统「NUM LOCK OFF」气泡，画布无响应；鼠标点击有效（点击后出现内存指示气泡）。因此无法完成「Quick Actions → Import plugin from manifest」这一步，也就没有生成真实的 Figma 文件、`.fig` 导出或共享链接。

替代交付：本插件 + `spec/` 下全部矢量与位图规范页。在有键盘输入的机器上，导入并运行约需 1 分钟即可得到同样内容的 Figma 页面。
