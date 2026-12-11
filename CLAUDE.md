# CLAUDE.md

本仓库的知识点抽取与题库生产统一入口：`/.workbuddy/skills/exam-kb/SKILL.md`。

- 页面判定规范：`.workbuddy/skills/exam-kb/references/admission-gate.md`
- 数据格式规范：`.workbuddy/skills/exam-kb/references/data-contract.md`
- 范围事实源：`manifest.jsonl`；各单元任务：`tasks/shard-<NN>.md`
- 提交前自检：`python3 scripts/validate.py --unit <unit_id>`

与 AGENTS.md 指向同一规范源；内容分叉时以 exam-kb 包内文件为准。
