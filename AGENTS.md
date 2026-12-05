<!-- bmad:context -->
<!-- Verified 2026-12-05 against cae674c3a592955a29be9d5b847efa659ba76f54. Managed by bmad-project-context; edits inside this block are replaced on refresh. Keep anything you want preserved outside the markers. -->

## VideoCraft

面向网页版 AI 短视频 SaaS 的绿地项目。产品需求覆盖原创视频、视频复刻/二次原创、超级导演、智能混剪、口播数字人、剪辑工作台、发布中心和后台管理；技术栈与应用架构尚未确定。

## Policy

- 团队沟通及项目文档使用中文；代码标识符、第三方 API 名称和命令保留其原有形式。
- 原创视频、视频复刻/二次原创、超级导演消耗算力；智能混剪、口播数字人不扣算力。不得因底层调用了 AI 服务而擅自改变此边界。
- 套餐/买断权限与算力扣费分别建模；“不扣算力”不等于“无权限限制”。具体权益、扣费单位、失败退款及重试规则未确定前，先澄清，不自行补设。
- 剪辑工作台、发布中心及其他未明确功能的算力计费规则须先确认，不按相似功能推断。

## Where things are

- 调整 BMAD 行为时，在 `_bmad/custom/` 中使用定制机制；不要直接修改安装副本 `.agents/skills/` 或初始化工具维护的 `_bmad/config.toml`。
- 查找 BMAD 产物位置时，读取 `_bmad/config.toml` 的 `core.output_folder`，不要另设平行规划目录。

## Running and verifying

- 当前尚无应用构建、启动或测试入口；不要把本机已安装的软件当作项目技术栈，也不要将猜测的命令写成可执行的项目说明。
- 应用代码落地后，依据实际构建配置验证运行与测试方法，再刷新本规范。

<!-- /bmad:context -->
