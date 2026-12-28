# Codex Cloud 支持 iPhone 和 iPad 实时预览，原生安装仍需 Xcode

- **外链原文**：[ChatGPT now lets you prototype iPhone apps right on your iPhone](https://9to5mac.com/2026/12/28/codex-cloud-iphone-ipad-app-previews/?extended-comments=1)，Zac Hall，9to5Mac。原页标注 2026-12-28 10:52（太平洋时间），即北京时间 2026-12-29 02:52。
- **X 原帖**：[OpenAI Developers 发布帖](https://x.com/OpenAIDevs/status/2137619257206976604)，北京时间 2026-12-29 02:38:40。官方在[续帖](https://x.com/OpenAIDevs/status/2137619269257191865)补充支持设备和方案。秒级时间由帖文 ID 换算。
- **官方文档**：[Codex Cloud 指南](https://learn.chatgpt.com/docs/cloud) · [OpenAI 帮助中心](https://help.openai.com/en/articles/20001545-using-codex-cloud)。
- **检索窗口**：北京时间 2026-12-29 00:02–04:02。9to5Mac 正文和官方发布说明均可读，归档日期按北京时间。

## 入选依据与热度

发布帖展示了从文字指令到可交互预览的流程，9to5Mac 补充了开发环境和原生安装的限制。[官方帖公开镜像](https://twstalker.com/OpenAIDevs/status/2137619257206976604)显示约 31.6 万次累计浏览、约 6,000 次点赞和 354 次转发。另有 [Wall St Engine 的同题帖](https://x.com/wallstengine/status/2137626162591678795)于北京时间 03:06:06 发布，[公开镜像](https://twstalker.com/wallstengine/status/2137626162591678795)显示约 1.7 万次累计浏览、86 次点赞、9 次转发。两组数据分别来自对应帖文的快照。X 原站计数、窗口内新增互动和媒体外链点击量未能独立核实。

## 中文译介

9to5Mac 将这次更新放在 Codex 的移动端工作流中理解。此前，报道所举的手机使用场景是连接电脑上的 Codex 任务并查看进度。新功能把预览所需的运行环境放到 Codex Cloud。具备权限的用户可选择已配置的云环境，描述想做的 iOS 应用，并在聊天旁打开交互预览，边操作边提出修改。

报道用 OpenAI 的滑雪游戏演示说明这一过程。开发者要求加入后空翻，Codex 修改 Swift 文件并在游戏里加上操作按钮。用户可以先试跳，再决定按钮位置或交互是否需要调整。9to5Mac 把这视为降低移动端原型迭代门槛的变化。

帮助中心说明，移动端可以使用已经发布的云环境，环境本身需在桌面端或网页端创建并发布。手机上的私有预览链接在浏览器打开，需要使用拥有该环境的账号登录。9to5Mac 报道称预览支持 SwiftUI 的一部分。OpenAI 明确说明，构建、签名和安装原生应用仍需要运行 Xcode 的 Mac。

## 核心观点

1. **云端预览可以直接操作。** 用户能在聊天旁体验当前版本，再让 Codex 按反馈修改。官方演示展示了交互流程，未提供一般项目的成功率数据。
2. **手机可以接续云端任务。** 已准备并发布的云环境可在手机上选择。创建和发布环境目前由桌面端或网页端完成。
3. **预览覆盖 iPhone 和 iPad。** 按 OpenAI 公告，适用于有 Codex Cloud 权限的 ChatGPT Plus、Pro 和 Business 用户。帮助中心列明 Android 和 Apple Watch 暂未纳入。
4. **原型验证与原生交付分别配置。** 浏览器预览阶段无需在本机设置 Xcode。原生构建、签名及安装仍需 Mac 和 Xcode。

以上为中文转述。平台范围、准入条件和安装要求来自官方文档。产品价值判断来自 9to5Mac 的报道，本次未独立实测预览兼容性。
