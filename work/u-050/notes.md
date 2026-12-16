# u-050 抽取说明（人工智能，66 页）

## 1. 页面判定（L1）

- 判定总页数：66 页（覆盖 1—66，无缺页）
- keep：46 页；background：0 页；reject：20 页；review：0 页
- reject 构成：COVER_TOC 5 页、ENV_CONFIG 3 页、EXAMPLE_ONLY 2 页、OPERATION_STEPS 8 页、UI_SCREENSHOT 1 页、VOLATILE_FACT 1 页
- 判定依据：`.workbuddy/skills/exam-kb/references/admission-gate.md`（admission-gate v1.0）

| 页 | page_class | 处置 | 说明 |
| --- | --- | --- | --- |
| 1 | cover | reject | COVER_TOC |
| 2 | toc | reject | COVER_TOC |
| 3 | fact_metric | keep | — |
| 4 | principle_policy | keep | — |
| 5 | comparison | keep | — |
| 6 | taxonomy_framework | keep | — |
| 7 | taxonomy_framework | keep | — |
| 8 | taxonomy_framework | keep | — |
| 9 | comparison | keep | — |
| 10 | mixed | keep | — |
| 11 | concept_definition | keep | — |
| 12 | taxonomy_framework | keep | — |
| 13 | taxonomy_framework | keep | — |
| 14 | mixed | keep | — |
| 15 | transition | reject | COVER_TOC |
| 16 | principle_policy | keep | — |
| 17 | mechanism_process | keep | — |
| 18 | taxonomy_framework | keep | — |
| 19 | mixed | keep | — |
| 20 | mechanism_process | keep | — |
| 21 | taxonomy_framework | keep | — |
| 22 | principle_policy | keep | — |
| 23 | mechanism_process | keep | — |
| 24 | mechanism_process | keep | — |
| 25 | principle_policy | keep | — |
| 26 | principle_policy | keep | — |
| 27 | example_dump | reject | EXAMPLE_ONLY |
| 28 | example_dump | reject | EXAMPLE_ONLY |
| 29 | mixed | keep | — |
| 30 | mixed | keep | — |
| 31 | mixed | keep | — |
| 32 | mixed | keep | — |
| 33 | mixed | keep | — |
| 34 | transition | reject | COVER_TOC |
| 35 | taxonomy_framework | keep | — |
| 36 | mechanism_process | keep | — |
| 37 | mechanism_process | keep | — |
| 38 | taxonomy_framework | keep | — |
| 39 | other | reject | VOLATILE_FACT |
| 40 | ui_screenshot | reject | OPERATION_STEPS |
| 41 | mechanism_process | keep | — |
| 42 | taxonomy_framework | keep | — |
| 43 | concept_definition | keep | — |
| 44 | mechanism_process | keep | — |
| 45 | ui_screenshot | reject | OPERATION_STEPS |
| 46 | ui_screenshot | reject | OPERATION_STEPS |
| 47 | concept_definition | keep | — |
| 48 | principle_policy | keep | — |
| 49 | mechanism_process | keep | — |
| 50 | ui_screenshot | reject | UI_SCREENSHOT |
| 51 | concept_definition | keep | — |
| 52 | mechanism_process | keep | — |
| 53 | fact_metric | keep | — |
| 54 | taxonomy_framework | keep | — |
| 55 | mechanism_process | keep | — |
| 56 | mixed | keep | — |
| 57 | ui_screenshot | reject | OPERATION_STEPS |
| 58 | taxonomy_framework | keep | — |
| 59 | ui_screenshot | reject | OPERATION_STEPS |
| 60 | ui_screenshot | reject | OPERATION_STEPS |
| 61 | ui_screenshot | reject | OPERATION_STEPS |
| 62 | ui_screenshot | reject | OPERATION_STEPS |
| 63 | config_or_command | reject | ENV_CONFIG |
| 64 | config_or_command | reject | ENV_CONFIG |
| 65 | config_or_command | reject | ENV_CONFIG |
| 66 | transition | reject | COVER_TOC |

## 2. 知识点（L2）

- 知识点总数：44 条（kb-u-050-001 ~ kb-u-050-044）
- 全部为 keep + objective；verified 一律 false，待人工复核后置 true
- 图表/结构图均已转述为 Markdown 表格，未保留截图引用
- source_pages 不含任何 reject 页

| 知识点 | 标题 | 来源页 |
| --- | --- | --- |
| kb-u-050-001 | 党中央关于人工智能发展的战略部署与政策脉络 | 3 |
| kb-u-050-002 | 国务院与各部委人工智能发展管理制度体系 | 4 |
| kb-u-050-003 | 人工智能发展三次浪潮与关键里程碑 | 5 |
| kb-u-050-004 | AI理论的三个主要流派：符号主义、连接主义、行为主义 | 6 |
| kb-u-050-005 | 人工智能、机器学习、神经网络、深度学习四层包含关系 | 7 |
| kb-u-050-006 | 机器学习三大主流门派：监督学习、无监督学习、强化学习 | 8 |
| kb-u-050-007 | 大模型四级演进（L1—L4）与三阶段工程范式 | 9 |
| kb-u-050-008 | DeepSeek技术破局的四项技术路径 | 10 |
| kb-u-050-009 | 智能体（AI Agent）定义与核心特征 | 11 |
| kb-u-050-010 | 人机交互模式的四个发展阶段 | 11 |
| kb-u-050-011 | 人工智能驱动银行业数智化转型的九大趋势 | 12 |
| kb-u-050-012 | AI落地的六大关键要素与实践要点 | 13 |
| kb-u-050-013 | 金融业大模型应用的阶段性特征与演进路径 | 14 |
| kb-u-050-014 | 中国银行“人工智能+”建设规划与“十五五”战略方向 | 16 |
| kb-u-050-015 | 中行人工智能建设历程与两类技术平台 | 17 |
| kb-u-050-016 | “326”人工智能体系总体架构 | 18 |
| kb-u-050-017 | 三大平台筑基：算力、技术、数据知识平台能力构成 | 19 |
| kb-u-050-018 | 两套机制保障：AI赋能机制与AI治理机制 | 20 |
| kb-u-050-019 | 六大人工智能应用范式与面线点三层赋能 | 21 |
| kb-u-050-020 | 人工智能应用落地方向：“631”赋能方向 | 22 |
| kb-u-050-021 | AI应用生命周期四阶段与两类环境举措 | 23 |
| kb-u-050-022 | 人工智能应用中的业务管理与运营闭环 | 24 |
| kb-u-050-023 | 人工智能应用的成本管理三项举措 | 25 |
| kb-u-050-024 | 人工智能应用的风险管控四项原则 | 26 |
| kb-u-050-025 | 运营、客服、审计、办公四大领域的智能化改造框架 | 29, 30, 31, 32 |
| kb-u-050-026 | 科技领域智能编码：三大核心领域与研发全流程赋能 | 33 |
| kb-u-050-027 | T-MTP人工智能模型技术平台定位与平台建设 | 35 |
| kb-u-050-028 | BOCAI平台模型管理的环境定位与闭环体系 | 36 |
| kb-u-050-029 | BOCAI平台运营机制：诉求收集与分级管理 | 37 |
| kb-u-050-030 | BOCAI平台五大功能范围 | 38 |
| kb-u-050-031 | AI助手“官办+民创”共建共享模式 | 41 |
| kb-u-050-032 | 菠菜市场：四类AI助手的分类与使用条件 | 42 |
| kb-u-050-033 | 菠菜学堂：大模型学习资料内容库四大类 | 43 |
| kb-u-050-034 | 知识库构建及管理方式：行内基础知识库与私域知识库 | 44 |
| kb-u-050-035 | 提示词工程核心逻辑：LLM是条件概率机器 | 47 |
| kb-u-050-036 | 金融行业提示词工程的必要性与标准差异 | 48 |
| kb-u-050-037 | 提示词工程的三个核心步骤与System Prompt模板 | 49 |
| kb-u-050-038 | 检索增强生成（RAG）的定义与作用 | 51 |
| kb-u-050-039 | RAG的数据索引与召回生成流程 | 52 |
| kb-u-050-040 | 参考文档位置对模型回答准确率的影响 | 53 |
| kb-u-050-041 | RAG切块策略四类方法 | 54 |
| kb-u-050-042 | 重排序的目的与流程 | 55 |
| kb-u-050-043 | 知识查询助手的构成要素与提示词规则 | 56 |
| kb-u-050-044 | 智能体助手的八类工作流节点能力 | 58 |

## 3. 题目（L3）

- 题目总数：50 道（未超过每课 50 题上限）
- 题型分布：judge 10 道、multi 15 道、single 25 道
- 每个知识点 ≤ 2 题；单选/多选均 ≥4 个带 “A. ” 前缀选项；判断题选项为 ["正确","错误"]
- 全部题目仅关联 keep + objective 知识点，answer 不依赖界面状态或软件版本

## 4. 混合页与拦截说明

- 第 10、14、29、30、31、32、33 页为混合页：仅抽取有明确证据的理论/框架结论，具体业务量、覆盖率、节省工时、项目清单等时点成效数据按 EXAMPLE_ONLY 不抽取。
- 第 40、45、46、50、57、59—62 页为界面操作类页面，按 OPERATION_STEPS / UI_SCREENSHOT 整页拒绝；第 63—65 页为 API 接入配置与命令示例，按 ENV_CONFIG 拒绝。
- 第 39 页为 BOCAI 版本迭代时间轴，版本号与功能明细随版本变化，按 VOLATILE_FACT 拒绝。
- 第 27、28 页为分领域场景建设成效统计（含大量业务量与截图），按 EXAMPLE_ONLY 拒绝。
- 第 1、2、15、34、66 页为封面、目录、章节过渡与致谢页，按 COVER_TOC 拒绝。
