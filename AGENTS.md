# AGENTS.md（跨工具统一入口）

本仓库的全部知识点抽取与题库生产工作，统一按项目执行包 `/.workbuddy/skills/exam-kb/` 执行：

- 规范源：`.workbuddy/skills/exam-kb/SKILL.md`（执行顺序与红线）
- 页面判定：`.workbuddy/skills/exam-kb/references/admission-gate.md`
- 数据格式：`.workbuddy/skills/exam-kb/references/data-contract.md`
- 范围事实源：`manifest.jsonl`（106 行，角色 extract / golden_set / duplicate_skip）
- 各单元任务：`tasks/shard-<NN>.md`

开工前必读上述四项；产出前自检 `python3 scripts/validate.py --unit <unit_id>`。本文件与 CLAUDE.md 指向同一规范源，内容分叉以 exam-kb 包为准。
