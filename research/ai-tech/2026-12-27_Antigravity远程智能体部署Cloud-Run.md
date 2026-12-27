# Google Antigravity 把远程智能体接到 Cloud Run，从对话发布 Web 应用

- **发布帖**：[Varun Mohan（@_mohansolo）](https://x.com/_mohansolo/status/2136898716070227969)，北京时间 2026-12-27 02:55:30。
- **本轮传播帖**：[TestingCatalog（@testingcatalog）](https://x.com/testingcatalog/status/2136945614802071742)，北京时间 2026-12-27 06:01:51。帖文时间按 X 帖文 ID 换算。
- **外链原文**：[Deploy and host apps](https://antigravity.google/docs/apps/)，Google Antigravity 官方文档，正文可读，页面未标明发布日期。[TestingCatalog 前期报道](https://www.testingcatalog.com/google-will-let-users-publish-10-apps-for-free-via-antigravity/)，作者 Alexey Shabanov，页面日期 2026-12-16，未标明时区。
- **观察窗口**：北京时间 2026-12-27 04:00–08:00。以下为中文译介与核心观点。

## 入选依据与热度

TestingCatalog 在窗口内引用了 Mohan 的发布帖。[公开快照](https://twstalker.com/testingcatalog/status/2136945614802071742)显示，引用帖累计约 1.2 万次浏览、259 次点赞、8 次转发，被引用的发布帖约 19.5 万次浏览。两组数字对应两条帖文，未合并。快照未精确标出统计时刻，窗口内新增互动、独立读者和文档阅读量无法核实。

## 中文译介

Mohan 宣布，Antigravity 可以从 Google 托管的远程智能体会话部署应用。Google 的技术文档给出了具体路径：在远程对话中要求构建和发布，接入 Google Cloud 后，由智能体配置 Cloud Run 并返回可分享的 HTTPS 地址。应用需要持久化状态或用户账户时，可以接入 Cloud Firestore 和 Firebase Authentication。已有代码也可以通过 GitHub 仓库或远程项目资源导入。

发布帖和 TestingCatalog 的跟进都使用了面向所有用户的表述。本次查阅时，Google 的部署文档仍把 Antigravity Apps 插件列为 Google AI Pro 或 Ultra 个人账号可用，并明确列出不适用的套餐。远程智能体本身的开放范围更广。这两份公开说明尚未对齐，免费账号目前是否已实际取得部署入口仍待确认。文档另规定了 Starter Tier 的地区和账号资格，符合条件的项目最多托管 10 个应用。没有 Starter Tier 资格时，文档为符合插件要求的用户列出了使用已启用计费的标准项目的路径。

## 核心观点

1. **远程会话可以生成实际部署。** 官方文档确认，从对话发起部署后，Google Cloud Run 提供可访问的 HTTPS 端点，应用可以在会话结束后继续运行。
2. **有状态应用所需的组件可以一起配置。** 文档列出 Firestore 用于持久化，Firebase Authentication 用于 Google 登录。生成的访问规则决定访客和登录用户能读写哪些数据。
3. **插件资格和托管额度有各自的条件。** 开通远程智能体会话、能够安装 Antigravity Apps 插件，以及获得无费用 Starter Tier，分别适用不同条件。10 个应用是合格项目的上限，额度还与支持同一项目的其他 Google 工具共享。
4. **全量开放仍待核实。** 发布帖是对推出范围的公开描述，部署文档仍列有 Pro／Ultra 限制。本次核查确认了文档描述的功能，未通过各套餐账号实测部署入口。
