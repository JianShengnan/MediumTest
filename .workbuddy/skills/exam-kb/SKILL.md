---
name: exam-kb
description: 中级认证考试知识点抽取与题库生产统一规范。抽取、判定、出题、自检、提交全部按本包执行。
---

# exam-kb · 知识点抽取与题库生产统一执行包

本项目全部知识点抽取与题目生成工作按本包执行。任何执行单元（组员 / AI 会话）开工前必须读完本文件与两份引用规范。

## 执行顺序（硬性）

1. 读 `manifest.jsonl` 找到分配给自己的 `unit_id`（角色 `extract`）或 golden 任务（`g-01..g-07`）。
2. 对每个页面：按 `references/admission-gate.md` 判定处置（keep / background / reject / review），逐页写 `admission/<unit_id>.jsonl`。
3. 仅对 `keep` 页按 `references/data-contract.md` 产出知识点条目（`knowledge/<等级>/<unit_id>.md`）。
4. 仅对 `examability: objective` 条目按门禁 §5 出题（`questions/<等级>/<unit_id>.jsonl`）。
5. 自检：跑 `python3 scripts/validate.py --unit <unit_id>`，全绿才算完成。
6. 提交：一个执行单元一个分支（`shard-<NN>/<unit_id>`），PR 合并；不动他人文件。

## 引用规范（渐进披露）

- `references/admission-gate.md` —— 页面判定、四处置、混合页规则、出题条件。开工前必读。
- `references/data-contract.md` —— 编号、字段、溯源、模板、硬校验清单。产出前必读。

## 红线

- 不逐页凑知识点；一页 0 条是正常结果。
- 操作细节、界面字段不进理论题库；混合页只抽有证据的理论部分。
- 证据不足标 `review`，禁止推测补全。
- `verified` 默认 false；复核通过才置 true。
- 题目字段只允许 single / multi / judge 三枚举。
- 每课题目上限 50（上限非配额下限）。

## 输入物

- `manifest.jsonl`：106 个 PDF 范围冻结（64 extract / 7 golden / 35 duplicate_skip）。
- `tasks/shard-<NN>.md`：各执行单元的任务清单。
- `questions/golden/`：真题候选集（A06 产出）。
