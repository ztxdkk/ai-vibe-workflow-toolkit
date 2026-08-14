# AI Vibe Workflow Toolkit

[![Tests](https://github.com/ztxdkk/ai-vibe-workflow-toolkit/actions/workflows/test.yml/badge.svg)](https://github.com/ztxdkk/ai-vibe-workflow-toolkit/actions/workflows/test.yml)
[![Skills](https://img.shields.io/badge/Skills-4-0A7B83)](skills/)
[![Dependencies](https://img.shields.io/badge/Runtime_Dependencies-0-2F855A)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **让 AI 编程从一次性对话，变成可续接、可追踪、可验收的工程流程。**

面向 Codex、Claude Code、Cursor、Gemini CLI 等能够读取项目文件的 AI 编程助手，提供项目状态恢复、任务协作、进度反馈、证据化验收、交付审计和工作沉淀能力。

它不是“万能提示词合集”，也不是虚构的多智能体平台。核心是把容易丢失的聊天上下文转化为项目内可检查、可交接的文件和确定性脚本。

[English](README.en.md) · [架构设计](docs/architecture.md) · [完整示例](examples/support-summary-assistant/) · [通用启动提示词](docs/generic-bootstrap-prompt.md)

## 为什么需要它

| AI 编程常见问题 | 这套工具箱怎么处理 |
| --- | --- |
| 换个会话就忘记项目做到哪里 | 从规则、状态、清单、版本信息和验证证据恢复真实进度 |
| 只显示“处理中”，不知道具体在做什么 | 统一反馈 `inspecting`、`implementing`、`validating`、`blocked` 等关键阶段 |
| AI 写完代码后自己宣布完成 | 将实现、独立评审、人工接受和交付授权拆成不同门禁 |
| 单元测试通过，但真实数据流没有接通 | 验收时追踪真实产生、传递、读取、降级和错误路径 |
| 不确定某个 ZIP 或目录能不能发送 | 对准确候选检查哈希、危险路径、链接、重复条目和证据时效 |
| 工作很多，日报周报却只剩命令流水账 | 仅在明确要求时记录成果、判断、问题、经验和下一步 |

## 30 秒开始使用

```bash
git clone https://github.com/ztxdkk/ai-vibe-workflow-toolkit.git
cd ai-vibe-workflow-toolkit

# Codex 示例：安装四个技能
mkdir -p ~/.codex/skills
cp -R skills/portable-* ~/.codex/skills/
```

让 AI 先恢复项目事实：

```text
请使用 $portable-project-state，读取项目规则、状态和验证证据，
告诉我当前阶段、冲突、阻塞以及唯一安全下一步，先不要修改文件。
```

决定接入协作框架后：

```bash
python3 skills/portable-ai-collaboration/scripts/init_collaboration.py init /path/to/project
```

脚本只创建缺失文件，不会覆盖已有文件：

```text
AI_COLLAB.md                  # 权限、角色、命令和保护边界
.ai-collab/STATUS.md          # 当前阶段、阻塞和唯一下一步
.ai-collab/TASKS.md           # 任务范围、风险、状态和验收条件
.ai-collab/DECISIONS.md       # 重要决定、依据和替代方案
.ai-collab/VALIDATION.md      # 准确目标、检查结果和未证明部分
```

不支持技能目录的 AI，也可以直接读取对应的 `SKILL.md`、`references/` 和[通用启动提示词](docs/generic-bootstrap-prompt.md)。

## 工作流

```mermaid
flowchart LR
    A[恢复项目状态] --> B[锁定任务与范围]
    B --> C[实现并反馈进度]
    C --> D[验证准确目标]
    D --> E{人工或独立评审}
    E -->|返工| C
    E -->|接受| F[审计交付候选]
    F --> G[明确授权后交付]
    D -. 明确要求 .-> H[沉淀工作事实]
```

任务状态不是模糊的“做了/没做”，而是：

```text
backlog → ready → in-progress → review → accepted
                     ↓             ↓
                  blocked       rework
```

AI 完成实现后只能进入 `review`，不能自行把任务升级为 `accepted`。

## 四个核心技能

| 技能 | 解决的问题 | 默认行为 |
| --- | --- | --- |
| [`portable-project-state`](skills/portable-project-state/) | 接手旧项目、跨会话恢复、事实冲突 | 只读检查，给出一个安全下一步 |
| [`portable-ai-collaboration`](skills/portable-ai-collaboration/) | 角色边界、任务状态、进度反馈、交接验收 | 按风险选择 Solo / Review / Team 模式 |
| [`portable-release-audit`](skills/portable-release-audit/) | 交付包身份、完整性、危险路径与证据时效 | 不解压、不上传、不替用户授权 |
| [`portable-worklog`](skills/portable-worklog/) | 工作事实、日报周报素材、跨设备交接 | 只有用户明确要求时才记录 |

## 一条合格的状态反馈应该长这样

```text
[TASK-012][validating]
正在对准确候选运行接口契约测试和真实数据流检查。

已完成：实现修改、静态检查、单元测试 24/24。
未证明：生产配置与人工体验验收。
下一步：核对降级路径是否会泄露未脱敏输入。
```

遇到阻塞时，不只返回“执行失败”：

```text
[TASK-012][blocked][P1]
原因：当前环境没有读取目标服务配置的权限。
影响：无法验证真实降级路径，不能进入 accepted。
已尝试：本地配置检查、只读接口探测。
需要：人工批准只读访问，或提供脱敏后的配置样例。
```

## 为什么不只是提示词

- 四个独立技能都有明确触发条件、操作边界和渐进式参考资料。
- Python 脚本只使用标准库，可确定性检查项目状态、初始化协作文档、审计交付包和维护工作记录。
- 六项自动化测试覆盖初始化幂等性、危险 ZIP 路径、技能结构、项目状态识别和 worklog 数据隔离。
- GitHub Actions 在 Python 3.10 与 3.12 上持续验证。
- 公开示例展示一个 AI 客服摘要应用如何管理隐私决策、阻塞任务和验收证据。

```bash
python3 -m unittest discover -s tests -v
```

## 适合谁

- 使用 AI 编程助手开发真实项目，希望跨会话持续推进的人。
- 需要让多个 AI 会话或角色交接，但不想引入重型平台的个人开发者。
- 关心“测试通过是否真的能交付”的工程师和团队。
- 希望把 AI 协作过程沉淀为可复用工程能力的 Vibe Coding 实践者。

## 安全边界

- 不自动获得代码库、网络、账号或生产环境权限。
- 不自动启动多个 Agent，也不负责模型路由和消息传输。
- 不把自动化测试通过等同于人工验收或交付授权。
- 不应提交公司源码、内部文档、真实工作记录、凭据或个人绝对路径。
- 每个新公司或隔离环境都应创建全新的 worklog 数据目录。

详细边界见 [SECURITY.md](SECURITY.md)。

## Roadmap

- [ ] 提供更多 AI 应用项目示例与验收清单。
- [ ] 增加协作状态文件的结构化校验器。
- [ ] 提供可选的本地只读状态面板。
- [ ] 补充不同 AI 编程助手的接入示例。

如果你也遇到过 AI 跨会话失忆、进度不可见或“测试全绿但无法交付”，可以 Star 保存，或提交一个不包含敏感信息的 Issue / PR。

## License

[MIT](LICENSE)
