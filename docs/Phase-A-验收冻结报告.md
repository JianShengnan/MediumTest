# Phase A 验收与冻结报告

- 冻结日期：2026-12-11
- 冻结范围：仓库骨架、准入门禁规范、数据契约、校验工具链、试运行产物、人工抽检与交叉复核机制
- 冻结版本：**admission-gate v1.0 · data-contract v1.0 · spotcheck-v1.0**
- 冻结依据：A09 端到端试运行（u-030）全链路通过且经人工确认抽取准确；A01–A08 结构性工作全部完成并有校验证据。

## 1. 验收结论

| 验收项 | 结果 |
| --- | --- |
| 范围正确 | manifest 106 PDF：64 抽取 / 7 真题 / 35 不派发；抽取权重 4856 页；D32 只派 76 页版 ✅ |
| 格式正确 | `validate.py`：结构/溯源/编号/题型/引用完整性校验，u-030 全绿；单测 9/9 + 交叉复核单测 8/8 ✅ |
| 门禁有效 | u-030 准入率 43.5%（keep 20 / reject 23 / background 3），操作截图与分步操作章节被硬拒 ✅ |
| 真题可追溯 | 350/350 结构合格；68 题源无解析已标记；11 题跨文件重复已标记 ✅ |
| 争议项不发布 | 全部条目 `verified=false`，隔离与存疑机制已由状态器承载 ✅ |
| 协作可执行 | 统一执行包 + 双入口 + 9 份任务说明 + PR 模板 + 看板就绪 ✅ |

## 2. 成果交付物清单

### 2.1 规范与执行包（随仓库分发，组员 clone 即生效）

| 交付物 | 路径 | 说明 |
| --- | --- | --- |
| 统一执行包 | `.workbuddy/skills/exam-kb/`（SKILL.md + references） | 执行顺序、红线、规范入口 |
| 准入门禁规范 **v1.0** | `.workbuddy/skills/exam-kb/references/admission-gate.md` | 四处置枚举、混合页规则、按题型出题条件 |
| 数据契约 **v1.0** | `.workbuddy/skills/exam-kb/references/data-contract.md` | 编号/字段/溯源/7 项硬校验 |
| 跨工具入口 | `AGENTS.md`、`CLAUDE.md` | 双入口指向同一规范源 |

### 2.2 任务分配与协作

| 交付物 | 路径 | 说明 |
| --- | --- | --- |
| 单元清单 | `manifest.jsonl`（106 行） | sha256、页数、角色、unit_id |
| 9 份分片 | `docs/分片-9份.csv` | 64 课件按页数 LPT 均衡，530–550 页/份 |
| 任务说明 | `tasks/shard-01..09.md` | 课件清单、输出位置、自检与提交约定 |
| PR 模板 | `.github/PULL_REQUEST_TEMPLATE.md` | 抽检结论必填节、标签约定 |

### 2.3 工具链（scripts/，均含确定性校验）

| 交付物 | 路径 | 说明 |
| --- | --- | --- |
| manifest 构建 | `scripts/build_manifest.py` | A01 |
| 真题解析 | `scripts/parse_golden.py` | A06，350 题 → `questions/golden/` |
| 页清单与抽样 | `scripts/sample_pages.py` | A07，开发集 237 页 / 验收集 60 页 |
| 校验器 | `scripts/validate.py`（单测 `tests/test_validate.py` 9/9） | A08 |
| 抽检抽样 | `scripts/sample_spotcheck.py` | 确定性抽样（seed=unit_id） |
| 抽检页生成 | `scripts/build_spotcheck_html.py` | 大图 + 通过/不通过/存疑 + 导出 JSON |
| 交叉复核 | `scripts/cross_check.py`（单测 `tests/test_cross_check.py` 8/8） | 不相同率、分歧分类、重抽判定 |
| 进度状态器 | `scripts/build_status.py` | `spotcheck/status.json` + 进度总览 |

### 2.4 试运行产物（u-030，抽取质量的实证基线）

| 交付物 | 路径 | 说明 |
| --- | --- | --- |
| 页级判定 | `admission/u-030.jsonl`（46 行） | reject 带 reject_reason |
| 知识点 | `knowledge/初级/u-030.md`（28 条） | 含图表转述、易错点、溯源 |
| 题目 | `questions/初级/u-030.jsonl`（34 题：16/9/9） | 全部带 source_kb_id + 页码溯源 |
| 人工审核页 | `pilot/u-030/审核报告.html` | 三层联动审核（已完成人工确认） |
| 抽检页 | `spotcheck/pages/u-030.html` | 抽检样本 6 知识点 + 5 题 + 3 审计页 |
| 真题库 | `questions/golden/golden_raw.jsonl` + 核对报告 | 350 题 |

### 2.5 抽检与复核机制（spotcheck-v1.0）

| 交付物 | 路径 | 说明 |
| --- | --- | --- |
| 流程文档 | `docs/抽检与交叉复核流程.md` | 角色判定口径、不相同率阈值 10%、重抽闭环 |
| 样本 | `spotcheck/samples/*.json` | 双人共用同一确定性样本 |
| 结果目录 | `spotcheck/results/`（待填充） | 抽检结果 JSON |
| 交叉报告 | `spotcheck/cross/`（待填充） | 不相同率与分歧清单 |
| 进度状态 | `spotcheck/status.json` + `spotcheck/进度总览.md` | 单元状态机、需重抽清单 |
| 进度看板 | `dashboard/index.html` | 本地/GitHub 双模式、PR 进度、推送结果、溯源覆盖率 |

## 3. 冻结后的执行约定

1. 全量生产（Phase B/C）按 **admission-gate v1.0 + data-contract v1.0** 执行；修订须升版本号并记录变更，禁止静默改判定。
2. 每个单元完成抽取即触发抽检流程（样本 → 双人独立抽检 → 交叉复核 → 状态器刷新 → PR 记录结论）。
3. 看板「需重新抽取清单」为唯一重抽依据；重抽仅限备注指出的条目。
4. `spotcheck/samples/`、`results/`、`cross/`、`status.json` 随每次抽检提交进仓库，保证进度可审计。

## 4. 遗留与移交事项

- u-030 的正式双人抽检尚未执行（样本与抽检页已就绪，作为机制首跑）。
- 200 题 `course=null` 的真题归属核实（不影响冻结；归属映射在全量阶段补齐）。
- 独立验收集（60 页）复核在 A10 收尾执行；当前冻结以试运行 + 人工确认为依据。
- 仓库尚未推送本轮新增文件；推送与 PR 建立并入统一推送环节。
