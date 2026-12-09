# Figma 交付说明（原「环境边界」文件，v1 结论已作废）

> 本文件 v1 曾记录「本机键盘输入送不进 Figma 画布，因此无法交付 Figma 文件」。返修轮 1 复核后确认该判断有误，已实际交付在线文件与 `.fig`，故原文作废，现只保留交付事实与取证位置。

## 已交付

| 项 | 值 |
| --- | --- |
| 在线 Figma 文件 | https://www.figma.com/design/7BZ1QOkJCp4lqFZsTN1agh/2714-Co-branding-Spec-Builder |
| 共享权限 | Anyone with the link → **can view**（只读） |
| 页面 | 「04 联合标识」，页面 node-id `1:2` |
| 源文件 | `figma/2714-co-branding.fig`，372,424 B，sha256 `028b3b567e2ec7280a125debbe8b6dba913e74e8d40fd7b8cb6099bc726a0322` |
| 匿名验证 | `out/evidence/figma/figma-anon-verify.txt`、`oembed.json`（无 cookie 请求 oEmbed，HTTP 200 且返回文件名与 key） |
| 实例级替换截图 | `out/evidence/figma/swap-{3,12}-{before,after}.png` |
| 取证说明 | `out/evidence/figma/README.md` |

## v1 判断错在哪

不是「键盘送不进画布」，而是**中文输入法**吃掉了空格与字母：键入 `2714 Co-branding Spec Builder` 会掉成 `Co-brandingSpecBuilder`，并弹出 IME 候选窗。改用剪贴板粘贴（`Set-Clipboard` + `Ctrl+V`）后输入恢复正常，插件得以在 Figma 里运行、页面真实生成。

## 仍然有效的替代素材

1. `spec/svg/pages/*.svg` 与 `spec/svg/figures/*.svg`：可直接拖进 Figma / Illustrator，或作为 `Place image` 使用。
2. `spec/2714-co-branding-spec.pdf` + `spec/screenshots/*.png`：规范页成品，用于评审与打印。
3. `figma/` 下的插件：任何机器上 `Import plugin from manifest…` 后运行即可复现同一页面。
