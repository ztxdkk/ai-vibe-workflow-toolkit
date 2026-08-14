# AI Vibe Workflow Toolkit

一套工具无关、基于文件、可验证的 AI 辅助开发工作流。

它解决的不是“让 AI 多写一点代码”，而是让 AI 编程在跨会话、跨模型和跨电脑后仍然知道：当前项目是谁、任务做到哪里、为什么这样决策、验证了什么、还有什么没有证明。

[English README](README.md)

## 核心能力

- 恢复可信项目状态，不把聊天记忆当事实源。
- 在检查、规划、实现、验证和阻塞阶段提供有效进度反馈。
- 分离实现、评审、人工接受和交付授权。
- 用统一任务状态记录范围、风险、证据和下一步。
- 在发布前检查准确目录或压缩包，而不是借用旧版本结论。
- 只有用户明确要求时才记录工作和生成报告。

## 四个技能

| 技能 | 作用 |
| --- | --- |
| `portable-ai-collaboration` | AI 协作模式、任务状态、进度反馈、阻塞、交接和验收 |
| `portable-project-state` | 项目接手、状态恢复、证据排序和冲突处理 |
| `portable-release-audit` | 目录与压缩包审计、哈希、证据时效和交付门禁 |
| `portable-worklog` | 明确触发的工作记录、日报周报素材和跨设备交接 |

这是一套协作协议、脚手架和确定性检查工具，不是自动多智能体平台，也不会自行部署、上传或发布。

## 快速开始

支持技能目录的 AI，可将 `skills/portable-*` 安装到对应技能目录。Codex 示例：

```bash
mkdir -p ~/.codex/skills
cp -R skills/portable-* ~/.codex/skills/
```

不支持技能机制的 AI，可以直接读取相关 `SKILL.md`、`references/`，并使用[通用启动提示词](docs/generic-bootstrap-prompt.md)。

初始化项目协作文件：

```bash
python3 skills/portable-ai-collaboration/scripts/init_collaboration.py init /path/to/project
```

脚本只创建缺失文件，不覆盖已有文件。初始化后应根据真实项目填写命令、保护目录、风险边界和验收标准。

## 推荐流程

```text
恢复项目状态
→ 定义任务范围和验收标准
→ 实现并反馈关键进度
→ 验证准确目标
→ 人工或独立评审
→ 审计交付候选
→ 明确授权后交付
```

完整示例见 [`examples/support-summary-assistant`](examples/support-summary-assistant/)。

## 测试

```bash
python3 -m unittest discover -s tests -v
```

全部脚本只依赖 Python 标准库。

## 安全边界

- 不提交公司源码、内部材料、工作记录、聊天日志或绝对用户路径。
- 不提交 API Key、Token、私钥或生产配置。
- 自动测试通过不代表人工验收，更不代表获得发送和部署授权。
- 换公司或设备后必须创建新的空 worklog 数据目录。

更多内容见[架构说明](docs/architecture.md)、[安全策略](SECURITY.md)和[贡献指南](CONTRIBUTING.md)。

## License

[MIT](LICENSE)
