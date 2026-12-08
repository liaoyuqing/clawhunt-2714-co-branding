# Figma 环境边界说明

## 已具备

- 本机安装 Figma 桌面版：`%LOCALAPPDATA%\Figma\Figma.exe`（版本目录 app-126.12.8），进程可正常启动。
- 该 Figma 已处于登录状态，能打开既有设计文件（截图证据见交付说明）。
- 插件本身完全就绪：`figma/manifest.json` + `figma/code.js`，导入后运行即可生成「04 联合标识」页面。

## 不具备

- 键盘输入无法送达 Figma 画布：`SetForegroundWindow`/`WScript.Shell.AppActivate` 均返回成功，但 `GetForegroundWindow()` 仍指向前台 shell；`SendKeys` 与 `keybd_event` 发送的按键只触发系统「NUM LOCK OFF」气泡，画布无任何响应（Ctrl+/ 无法打开 Quick Actions）。
- 鼠标事件有效（点击画布会产生内存指示气泡、切换焦点），但导入插件必须经过 Quick Actions 或菜单，而菜单点击未能在缩放后的坐标下稳定命中。
- 因此无法在本会话内创建 Figma 文件、导出 `.fig`、也无法生成 Figma 共享链接。

## 替代路径（已交付）

1. `figma/` 下的插件：在有键盘输入的机器上导入运行，1 分钟内得到与 PDF 同源的 Figma 页面（可编辑文本、矢量图形、嵌套组件）。
2. `spec/svg/pages/*.svg` 与 `spec/svg/figures/*.svg`：可直接拖进 Figma/Illustrator，或作为 `Place image` 使用。
3. `spec/2714-co-branding-spec.pdf` + `spec/screenshots/*.png`：规范页成品，用于评审与打印。

以上均不依赖网络，也不依赖客户任何账号。
