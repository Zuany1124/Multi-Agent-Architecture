# Claude Context

先阅读 `AGENTS.md`，再阅读 `.claude/context.md` 和 `.claude/rules.md`。

本仓库是 UKEN Web3 Agent 后端项目。代码修改必须遵守 `AGENTS.md` 中的分层、命名和中文注释规范。

关键约束：

- 不要把业务逻辑写进 `app/main.py`。
- 不要为了架构示例批量创建空业务文件。
- 新增业务域优先使用 `app/modules/<domain>/client.py`、`schemas.py`、`service.py`。
- Agent 工具统一放在 `app/agents/tools/`，不要新增顶层 `app/tools/`。
- 新增 node 使用 `xxx_node.py`。
- 新增 graph 使用 `xxx_graph.py`。
- RAG 相关占位文件先保留，除非用户明确要求清理。
- 以测试和文档作为行为变更的依据。
