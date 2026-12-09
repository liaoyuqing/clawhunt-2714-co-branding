# 验收对照（S2-BRAND-004 · 2714）

返修轮 1 更新：补交真实 Figma 文件（在线链接 + `.fig`）与组件实例级替换截图。PDF / SVG / 占位清单 / 替换稳定性取证保持 v1 原状。

## 交付物索引

| 项 | 位置 |
| --- | --- |
| 在线 Figma 文件 | https://www.figma.com/design/7BZ1QOkJCp4lqFZsTN1agh/2714-Co-branding-Spec-Builder （Anyone with the link → **can view**） |
| Figma 源文件 | `figma/2714-co-branding.fig`，372,424 B，sha256 `028b3b567e2ec7280a125debbe8b6dba913e74e8d40fd7b8cb6099bc726a0322` |
| 匿名访问验证 | `out/evidence/figma/figma-anon-verify.txt`、`oembed.json` |
| 实例级替换截图 | `out/evidence/figma/swap-{3,12}-{before,after}.png` |
| 取证说明 | `out/evidence/figma/README.md` |
| 规范页 PDF | `spec/2714-co-branding-spec.pdf`（10 页 A4 横向，v1 未改） |
| 矢量源 | `spec/svg/pages/p01..p10.svg`、`spec/svg/figures/*.svg`（v1 未改） |

## AC 逐条对照

### AC1 · Figma 页面包含 4 种并列方式的规范图，且都标出以 X 计的间距

在线文件页面 `04 联合标识`（页面 node-id `1:2`）内，四块规范图按 A / B / C / D 分栏摆放，每块都带间距标注文本：

| 并列方式 | 图层可见文本 | 标注值 |
| --- | --- | --- |
| A 横向并列（中间竖分隔线） | 「1X = 32px」「H = 64」「0.75H」 | 净距 1X，1px 分隔线内含于 1X |
| B 上下排列（中间横分隔线） | 「0.75X = 24px」 | 行距 0.75X |
| C「×」联名 | 「× 高 0.5H」「两侧各 0.75X」 | × 0.5H，两侧 0.75X |
| D 主办 / 协办 / 支持 | 「1 : 0.75 : 0.625」「行间 1.5X / 1X」 | 三级比例 + 行距 |

旁证：`spec/screenshots/p02-*.png`、`p03-*.png` 与 `data/brand-spec.json` 的数值一致；`python tools/validate_spec.py` 第 2 项「并列间距均为 X 的倍数」PASS。

### AC2 · 3 / 6 / 12 / 24 四种标志墙模板，替换单元格内容后布局不变

模板在在线文件里是**真组件**（组件节点，非画板）：

| 组件 | 网格 | 单元格 | 内边距 | 间距 | node-id |
| --- | --- | --- | --- | --- | --- |
| `Wall/3 格（3×1）` | 3×1 | `Cell/320×160` | 24 | 16 | `1:289` |
| `Wall/6 格（3×2）` | 3×2 | `Cell/320×160` | 24 | 16 | — |
| `Wall/12 格（4×3）` | 4×3 | `Cell/240×120` | 20 | 12 | `1:320` |
| `Wall/24 格（6×4）` | 6×4 | `Cell/160×80` | 16 | 8 | — |

实例级替换取证（3 格与 12 格两档，替换前 / 替换后各一张原生画布截图）：

| 实例 | node-id | 截图 |
| --- | --- | --- |
| 3 格替换前 | `2:92` | `out/evidence/figma/swap-3-before.png` |
| 3 格替换后 | `2:102` | `out/evidence/figma/swap-3-after.png` |
| 12 格替换前 | `2:115` | `out/evidence/figma/swap-12-before.png` |
| 12 格替换后 | `2:152` | `out/evidence/figma/swap-12-after.png` |

- 截图里同一实例的尺寸读数：3 格 `992×160`，12 格 `996×384`，替换前后完全一致；单元格实例为 `320×160` / `240×120`。
- 替换做法：只对实例内部 `slot-label` 文本做覆写（override），网格、内边距、间距、行列都不动。
- 复现插件：`figma/swap-demo/manifest.json` + `code.js`。

### AC3 · 视觉等高不少于 3 步

在线文件「视觉等高」区共 5 步（量外框 → 辅助框 → 面积 → 求系数 → 光学复核）+ 参数卡；`data/visual-height-report.json` 给出 18 行的面积 / ρ / s / 显示高度，`python tools/visual_height.py --check` 全量复算一致（容差 0.005，触限幅 0 个）。

### AC4 · 占位名称全虚构

平台方「汇屿空间」+ 18 个占位合作方（示例科技、示例资本、星桥数据、蓝湾实业、云杉咨询、拓远物流、明澜传媒、恒穗农业、北辰医疗、澄合教育、屿见文旅、森野食品、拓朴能源、汇川智造、青禾生物、有余金融、白鹭设计、三川零售）均为虚构，在线文件第 18 行清单与 `data/placeholder-logos.json` 一一对应；`tools/validate_spec.py` 会扫描规范页文本确认真实企业名不出现。

## 机器自检

```powershell
python tools/validate_spec.py        # 29 项，全 PASS
python tools/visual_height.py --check
```

Figma 侧自检：文件已按 `Plugins → Development → 2714 Co-branding Spec Builder` 在本机 Figma 桌面版实际生成（页面 `04 联合标识`），`.fig` 由 `File → Save local copy…` 导出，在线链接由 `Share → Anyone with the link → can view` 生成并做了匿名 oEmbed 校验（HTTP 200，返回文件标题与 key）。
