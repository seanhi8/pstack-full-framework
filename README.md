# pstack — Full Engineering Execution Framework (Antigravity Plugin)

**完整工程执行框架（Antigravity 跨平台适配版）**

本仓库基于 Lauren Tan (`@poteto`) 开源的 [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack)（MIT License）进行 Antigravity 原生适配与封装，提供：
- **完整执行主入口技能 [`full-engineering-framework`](skills/full-engineering-framework/SKILL.md)**：无缝桥接 `Elemental-Agent-Skills`（原则/目标/实证调研治理闭环）与 `pstack` 全套执行体系；
- **22 套任务剧本（Playbooks）**：`feature`、`bug-fix`、`refactoring`、`investigation`、`perf-issue`、`hillclimb`、`prototype`、`multi-phase-plan`、`shipping` 等；
- **24 条工程原则叶子技能（`principle-*`）** 与 **专用技能**（`architect`、`blast-radius`、`interrogate`、`arena`、`tdd`、`benchmark-checklist`、`no-comments`、`unslop`、`technical-writing` 等）；
- **2 个 Antigravity 适配子 Agent**：[`poteto-agent`](agents/poteto-agent.md) 与 [`comment-sicko`](agents/comment-sicko.md)。

> **Antigravity 专属适配亮点**：
> - 仅对外暴露主入口 `full-engineering-framework`（其余 60 个内部子技能按需路由加载，不占主对话上下文，并隐藏了 Cursor 专属的 `setup-pstack`）；
> - 自动将 Cursor 专属调用（`Task`、`todolist`、`cursor-team-kit`、Cursor 模型别名、`~/.cursor/`）硬映射到 Antigravity 原生工具（`invoke_subagent`、`run_workflow`、`update_steps`、`browser`）；
> - 全部 584+ 文本与脚本统一纯 LF（`\n`），支持 **Windows / macOS / Linux** 直接部署。

---

## 跨电脑一键部署（Windows / macOS / Linux）

### macOS / Linux
```bash
git clone https://github.com/seanhi8/pstack-full-framework.git \
  ~/.gemini/config/plugins/pstack
```

### Windows (PowerShell)
```powershell
git clone https://github.com/seanhi8/pstack-full-framework.git `
  "$env:USERPROFILE\.gemini\config\plugins\pstack"
```

> 建议与极简治理插件 [elemental-agent-skills](https://github.com/seanhi8/elemental-agent-skills) 搭配安装。
> 装好两个插件后，开新项目时只需口头说 **“用极简框架”** 或 **“用完整框架”** 即可自由切换。

---

## 运行验证测试

```bash
# Windows
python tests/test_pstack_plugin.py

# macOS / Linux
python3 tests/test_pstack_plugin.py
```

---

## Credits & License

Original `pstack` by Lauren Tan (`@poteto`) — [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack).
Released under the [MIT License](LICENSE).
