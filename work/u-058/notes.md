# u-058 抽取笔记（中级 · 科技安全合规及监管遵从）

- 源文件：`pdfs/中级/8-科技安全合规及监管遵从.pdf`，111 页
- 网格批次：28 个网格（每网格 4 页，末网格 3 页），按批读图后即时落盘
- 判定结果：keep 93 页 / reject 18 页 / background 0 页 / review 0 页
- reject 原因分布：COVER_TOC 7、EXAMPLE_ONLY 11
- page_class 分布：comparison 6、concept_definition 3、cover 2、example_dump 11、mechanism_process 11、mixed 1、principle_policy 33、taxonomy_framework 39、toc 3、transition 2
- 知识点：87 条（全部 keep + objective，verified=false）
- 题目：50 道（single 33 / multi 11 / judge 6），每知识点 ≤2 题，未超 50 题上限

## 判定要点

- 第 33—37、93—98 页为课后「练习」页：只有题面、无答案与解析，按 `EXAMPLE_ONLY` 拒绝，不据题面反推知识点。
- 第 38、99 页为章节过渡目录页、第 2、50、69 页为目录页、第 1、111 页为封面与致谢页：按 `COVER_TOC` 拒绝。
- 第 103 页「配合检查」为混合页：仅抽取三阶段配合检查机制、非现场检查审签与境外机构赴总行检查安排等有明确原文的理论部分，检查清单与具体操作细节不抽取。
- 第 25—32 页为监管评级八个维度，逐维度抽取为指标框架与量化口径两类知识点，量化公式按原文转写为 Markdown 表格。
- 第 60—64 页为 CAT 成熟度五级，按级别合并为 1 条比较型知识点（`source_pages` 列出 61—64），避免逐页拆分导致语义重复。

## 图表转述

- 所有含图/表的页面均转为 Markdown 表格（监管文件章节框架、监管模式对比、地区监管强度、CAT 成熟度分级、DORA 五大支柱、制度分级/分类/分层矩阵等），未保留截图引用。

## 自检

- `python3 scripts/validate.py --unit u-058` 全绿。
- reject 页未出现在任何知识点的 `source_pages` 中；题目 `source_kb_id` 均指向 keep + objective 知识点。
