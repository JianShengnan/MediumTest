# u-013 抽取说明（软件工程实践，75 页）

## 一、输入与流程
- 课件：`pdfs/初级/20-软件工程实践.pdf`（75 页，manifest 角色 extract，与 `pdfs/中级/重复/26-软件工程实践.pdf` 同一 sha256，后者为 duplicate_skip）
- 页图：`.venv/bin/python scripts/make_grids.py u-013 "pdfs/初级/20-软件工程实践.pdf"` → 19 个 2×2 网格，去重页 0。
- 判定：逐网格（每格 4 页）read_image 视觉判定，判定结果按页增量写入 `admission/u-013.jsonl`；知识点/题目同样增量落盘后由本脚本汇总。
- 判定依据：`references/admission-gate.md`（admission-gate-v1.0）；格式依据：`references/data-contract.md`（data-contract-v1.0）。

## 二、L1 页判定结果（75 页全覆盖）
- keep 64 页 / background 3 页 / reject 8 页 / review 0 页。
- 拒绝明细：COVER_TOC 8 页

| 页码 | 判定 | reject_reason | 说明 |
| --- | --- | --- | --- |
| 1 | reject | COVER_TOC | 封面页（软件工程实践，中国银行软件中心，2026年5月） |
| 2 | reject | COVER_TOC | 目录页（五章：软件工程概论/软件需求分析/软件设计方法/程序编码/软件测试） |
| 34 | reject | COVER_TOC | 第二章过渡页（软件需求分析，目录重复版式） |
| 49 | reject | COVER_TOC | 第三章过渡页（软件设计方法，目录重复版式） |
| 61 | reject | COVER_TOC | "软件设计基础"小节导航页，仅列出子项名称（自顶向下逐步细化/软件结构/程序结构/结构图/模块化/抽象化/信息隐藏），无定义与结论 |
| 62 | reject | COVER_TOC | 第四章过渡页（程序编码，目录重复版式） |
| 68 | reject | COVER_TOC | 第五章过渡页（软件测试，目录重复版式） |
| 75 | reject | COVER_TOC | 结束页（谢谢） |

- background 页：6、27、29（历史统计图、螺旋/喷泉示意图、小节导航性质内容，参考价值有但无法出客观题）。

## 三、页类分布
| page_class | 页数 |
| --- | --- |
| mechanism_process | 32 |
| principle_policy | 15 |
| concept_definition | 8 |
| taxonomy_framework | 8 |
| toc | 5 |
| fact_metric | 2 |
| other | 2 |
| transition | 2 |
| cover | 1 |

## 四、知识点产出
- 共 59 条知识点，编号 kb-u-013-001 ~ kb-u-013-059 连续。
- disposition：keep 59 条，background 0 条，review 0 条。
- examability：objective 59 条，background 0 条。
- `verified` 全部为 false（未人工复核）。
- 溯源页全部为 keep 页，source_pages 与 reject 页交集为空：[]。
- 一页 0 条知识点的页：无。
- keep 页 64 页全部被知识点 source_pages 覆盖（59 条知识点覆盖 64 页，多页合并见下）。
- 多页合并条目：kb-u-013-004([7, 8])、kb-u-013-025([31, 32])、kb-u-013-029([37, 38])、kb-u-013-048([58, 59])、kb-u-013-059([73, 74])。

## 五、题目产出
- 共 50 题，编号 q-u-013-001 ~ q-u-013-050 连续，未超每课 50 题上限。
- 题型：single 27 / multi 18 / judge 5；无填空、简答。
- 难度分布：1 星 19 题、2 星 31 题、3 星 0 题。
- Bloom：remember 29 / understand 21 / apply 0 / analyze 0。
- 覆盖知识点 49 条，每知识点最多 2 题，同课程内无语义重复。
- 全部题目 source_kb_id 均指向 keep + objective 知识点；source_ref 页码均落在该知识点 source_pages 内。
- 干扰项取自同章节同域概念（如系统软件/支撑软件、概要设计/详细设计、确认/验证、单元/集成/确认测试）。

## 六、判定要点与风险
- 本课件为通用软件工程教材内容（结构清晰、结论稳定），几乎无界面截图与操作步骤页，因此 reject 比例低（8/75，10.7%），主要为封面/目录/过渡页/结束页与示意图重复页。
- 第 6 页软硬件成本占比曲线（1950—1985）为历史统计图，无稳定可考结论，置 background 且不出题。
- 第 27、29 页为螺旋模型螺旋图与喷泉模型示意图，属第 26、28 页文字结论的图示化，置 background 避免重复出题。
- 第 61 页"软件设计基础"为小节导航页（仅列 7 个子项名称、无定义），按 COVER_TOC 拒绝；其子项内容在本课件后续页未展开，无证据补全，未产出知识点。
- 第 10 页软件规模划分表（人员数/期限/代码行数）为原文稳定的分类表，保留为 keep 并出 1 题；如后续认为该类量化门槛属"随行业惯例变化"的内容，可下调为 background。
- 第 44 页需求分析评审要点原文为 12 条密集清单，知识点按维度归并转述，题目仅取"技术风险"等原文可判定点，未逐条出题。
- 第 47 页原文"复盖"为课件原文用字，知识点转述为"覆盖"；其余原文表述按原样保留。

## 七、自检
- `python3 scripts/validate.py --unit u-013` → 全绿。
- 结构：admission 75 行（1..75 无缺页）；知识点 58 条编号连续；题目 50 题编号连续且 ≤50。
