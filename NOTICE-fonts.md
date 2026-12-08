# 字体与第三方资源

| 资源 | 用途 | 许可证 | 是否随仓库分发 |
| --- | --- | --- | --- |
| Noto Sans SC（Noto Sans SC VF，`C:\Windows\Fonts\NotoSansSC-VF.ttf`） | 规范页与 SVG 中的全部中英文字符；PDF 内嵌子集 | SIL Open Font License 1.1 | 否（只引用本机已安装字体） |
| Microsoft Edge（`msedge.exe --headless`) | 把 `spec/spec-page.html` 打印成 PDF | 随 Windows 提供，仅作本机渲染工具 | 否 |
| Pillow / pymupdf | 位图渲染与 PDF 自检 | HPND / AGPL-3.0（仅本地运行，不参与分发） | 否 |

## 字体使用说明

- 全部文字使用 Noto Sans SC 单一字族，字重 400 / 500 / 600 通过可变字体实例化得到。
- SIL OFL 1.1 允许嵌入与再分发子集；本项目不修改字体，也不单独分发字体文件，PDF 中只包含渲染所需的字形子集。
- 仓库内的 SVG 用 `<text>` 引用字体名 `Noto Sans SC`，在未安装该字体的机器上会用系统无衬线字体回退，字形位置不变。
- 未使用任何商业字体、未从网络下载字体、未使用客户提供的品牌字体。

## 商标与标志

仓库内全部标志（含平台标志「汇屿空间」）均为程序化生成的虚构占位字标，不含任何真实企业的商标、图形或字体。合作方名称见 `data/placeholder-logos.json`，均为虚构。
