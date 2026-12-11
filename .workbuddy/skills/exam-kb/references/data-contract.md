# 数据契约（data-contract v1.0）

> 版本状态：**已冻结（v1.0，2026-12-11）**。冻结依据：u-030 试运行 28 条知识点 + 34 题全部按本契约落盘并通过校验（编号、字段、枚举、溯源、引用完整性）。字段与校验规则自冻结起不再调整；新增字段须升版本并向下兼容。

## 1. 标识与文件组织

| 对象 | 编号规则 | 落盘位置 |
| --- | --- | --- |
| 抽取单元 | `u-001..u-064`（manifest 分配，禁止改号） | — |
| 知识点 | `kb-<unit_id>-<三位序号>`，如 `kb-u-028-007` | `knowledge/<等级>/<unit_id>.md`，一个单元一个 MD，内含多个知识点条目 |
| 题目 | `q-<unit_id>-<三位序号>`，如 `q-u-028-012` | `questions/<等级>/<unit_id>.jsonl`，一行一题 |
| 真题 | `q-golden-<三位序号>` | `questions/golden/golden.jsonl` |

一个 MD 文件包含多个独立知识点条目（每条以 `## kb-...` 标题分隔）；一个 JSONL 文件包含该单元全部题目。

## 2. 知识点条目格式（MD）

```markdown
## kb-u-028-007 GaussDB 同步复制三种模式

- unit_id: u-028
- level: 初级
- course: 业务需求编写与实务
- source_pdf: pdfs/初级/30-业务需求编写与实务.pdf
- source_pages: [12, 13]
- page_class: comparison
- disposition: keep          # keep | background | review
- examability: objective     # objective | background | none
- evidence: 原文第12页对比表：异步/半同步/强同步的 RPO 与性能差异
- extractor: <执行单元标识>
- prompt_version: admission-gate-v0.9
- verified: false            # 默认 false，人工复核后置 true
- revision: 1

### 定义
（一句话定义）

### 要点
- 要点1
- 要点2

### 图表转述
（如原页含图/表，必须转为 Markdown 表格或 Mermaid；不允许只贴截图引用）

### 易错点
- （同域易混概念，供干扰项使用）
```

## 3. 题目 JSONL 字段

```jsonc
{"id":"q-u-028-012",
 "type":"single",                  // 仅 single | multi | judge
 "course_id":"u-028",
 "stem":"题干",
 "options":["A. ...","B. ...","C. ...","D. ..."],   // judge 题为 ["正确","错误"]
 "answer":"B",                     // multi 为数组 ["A","C"]；judge 为 "正确"|"错误"
 "explanation":"解析（须引用知识点证据）",
 "difficulty":2,                   // 1-3
 "bloom":"apply",                  // remember|understand|apply|analyze
 "origin":"generated",             // generated | source
 "source_kb_id":"kb-u-028-007",
 "source_ref":{"pdf":"pdfs/初级/30-业务需求编写与实务.pdf","pages":[12]},
 "quota_tag":"course-u-028",
 "verified":false,
 "version":1}
```

## 4. 溯源与审核状态

- 每条知识点、每题必须能回溯到 `source_pdf + source_pages + evidence`；`source_ref` 缺失或页码超出该 PDF 实际页数视为非法。
- `verified` 默认 `false`；只有人工复核通过才置 `true`。答案冲突、证据不足、`review` 处置的条目一律不进入最终题库导出。
- `disposition`/`examability` 与题目联动：非 `keep` 知识点不得产出题目；`examability != objective` 不得产出题目。

## 5. 硬校验清单（A08 工具链实现）

1. 编号唯一、格式匹配规则。
2. 字段必填、枚举合法（`type` 三枚举；出现填空/简答即拒绝）。
3. 每课题目数 ≤ 50（上限，非最低配额）。
4. 题型比例按实际产出记录（不作为达标门槛）。
5. `source_ref` 页码合法；`source_kb_id` 必须存在于对应知识点文件。
6. 知识点 `disposition/verified` 与题目 `verified` 一致性检查。
7. SimHash 语义去重（同课程内）。
