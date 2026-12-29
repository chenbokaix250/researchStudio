# Claude Desktop 停止设备检查测试：离线发现与实际采集仍有多少未知？

- **外链原文**：[Tom’s Hardware 报道](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse)，Andrew Heinzman，2026-12-28 发布。[转载页](https://tech.yahoo.com/ai/claude/articles/anthropic-disables-hidden-claude-desktop-150500060.html)标注北京时间 23:05。另核对了 [Bill Toulas 在 BleepingComputer 的报道](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)。
- **X 原始回应**：[Anthropic 技术人员 Addy Osmani](https://x.com/addyosmani/status/2137276318526148657)，北京时间 2026-12-28 03:55:57。
- **窗口内传播**：[Unusual Whales 的 X 同题帖](https://x.com/unusual_whales/status/2137644579335889189)，北京时间 2026-12-29 04:19:17。两条帖文的秒级时间按帖文 ID 换算。
- **检索窗口**：北京时间 2026-12-29 04:04–08:04。媒体报道在窗口前发表，归档依据是窗口内出现的新传播。

## 入选依据与热度

这次讨论有可读的媒体报道、公开的开发人员回应，以及可以区分测试环境与生产环境的证据。[同题帖详情镜像](https://twstalker.com/unusual_whales/status/2137644579335889189)显示约 8.6 万次累计浏览、532 次点赞和 70 次转发。[账号公开资料页](https://twstalker.com/unusual_whales)的另一快照显示同帖约 21.8 万次累计浏览、约 2,000 次点赞和 188 次转发。两组为同一帖的镜像值。无法独立核实镜像的采样时刻、X 原站精确计数或外链点击量。同题帖的热度用于衡量事件传播。

## 中文译介

Andrew Heinzman 报道，开发者在 Claude Desktop 旧版中发现了名为 Umber Finch 的设备检查组件。报道援引的 Windows 离线观察记录了 153 次系统查询及一份有 136 个字段的报告，涉及设备、网络、系统配置和会话活动等信息。两篇媒体报道都区分了活动次数统计与实际输入内容。离线结果说明受测组件在该环境中的行为。生产环境中每台设备实际采集或上传了什么，还需服务方披露。

Anthropic 技术人员 Addy Osmani 在 X 上说，测试只对部分账户启用，目的是识别批量经营和转售账户的活动。他表示测试已经关闭，且没有读取聊天内容。BleepingComputer 援引研究者对更新版安装包的检查，称 Windows 与 macOS 的 20.3155.2 已移除该组件。两篇报道仍未给出受影响账户数量、生产环境字段明细和既有数据的保留或删除情况。

## 核心观点

1. **离线报告记录了字段范围。** 153 次查询和 136 个字段来自特定测试环境，不能据此估算生产环境收集量。
2. **测试状态和目的来自员工公开回应。** Osmani 说它用于账户滥用识别、只对部分账户启用，现已关闭。他关于聊天内容的表述属于公司人员说明。
3. **安装包检查提供了另一条证据。** BleepingComputer 引述研究者称，新版 Windows 和 macOS 安装包已移除组件。公开资料没有覆盖每个历史版本。
4. **实际采集与留存范围仍待披露。** 调查尚未确定有多少账户受影响，也未厘清哪些字段实际发送及相关数据如何处置。

以上为中文转述。正文涵盖媒体调查、员工回应及后续版本核查。
