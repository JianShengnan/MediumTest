# u-030 抽取与出题说明（数据库基础架构及日常运维 / GaussDB + TDSQL）

- 源文件：`pdfs/初级/31-新增信息系统运维管理应用实践-第2部分-数据库GaussDBTDSQL20260529.pdf`，共 46 页。
- 执行单元：u-030（shard-09），等级 初级，课程 信息系统运维管理应用实践。
- 判定模型：DeepSeek-V4.1-Flash(VLM)；门禁版本 admission-gate-v1.0；契约版本 data-contract-v1.0。

## 1. 页判定汇总（46 页，全部逐页判定）

- 处置分布：keep 18 / background 1 / reject 27 / review 0。
- 拒绝原因分布：COVER_TOC 9、ENV_CONFIG 5、OPERATION_STEPS 9、UI_SCREENSHOT 3、VOLATILE_FACT 1
- page_class 分布：comparison 2、concept_definition 4、config_or_command 5、cover 2、fact_metric 1、mechanism_process 5、mixed 4、step_by_step_operation 9、taxonomy_framework 4、toc 3、transition 4、ui_screenshot 3

## 2. 章节结构与判定依据

| 页段 | 内容 | 判定结论 |
| --- | --- | --- |
| 1–2 | 封面、目录 | reject（COVER_TOC） |
| 3–5 | 第一章 数据库技术形态和典型架构：三种典型架构、GaussDB 定义与特性、TDSQL 定义 | keep 3 页 |
| 6–7 | 目录重复页、章节过渡页 | reject（COVER_TOC） |
| 8–17 | GaussDB 架构（分布式/集中式组件）、物理机部署形态、3AZ 故障切换、ECS 云化集群、三大内核引擎、Astore/Ustore、统计信息、备份与恢复 | keep 10 页 |
| 18–19 | TPOPS/DBMind/DRS 的规格与部署配置 | reject（ENV_CONFIG） |
| 20–26 | 第二章 数据库部署形态（TDSQL）：过渡页、组件分布与机型规格、跨 AZ 五层架构、生产规模、主从切换、两阶段提交 | keep 3 页、reject 4 页 |
| 27–28 | 目录重复页、章节过渡页 | reject（COVER_TOC） |
| 29–36 | 第三章 日常运维：TPOPS 界面、重启/升级/备份策略/主备切换/性能参数等操作、容灾升主、WDR 与慢 SQL | keep 1 页、reject 7 页 |
| 37–44 | TDSQL 日常运维：过渡页、赤兔平台界面、建库与慢查询定位操作、慢查询排查维度、告警策略配置 | background 1 页、reject 8 页 |
| 45–46 | 备份与恢复（备份架构）、结束页 | keep 1 页、reject 1 页 |

## 3. 知识点产出

- 共 19 条：keep+objective 18 条，background 1 条。
- 编号 kb-u-030-001 ~ kb-u-030-019，连续无缺号。
- 覆盖页：p3(×1)、p4(×1)、p5(×1)、p8(×1)、p9(×1)、p10(×1)、p11(×1)、p12(×1)、p13(×1)、p14(×1)、p15(×1)、p16(×1)、p17(×1)、p23(×1)、p25(×1)、p26(×1)、p34(×1)、p43(×1)、p45(×1)。
- 所有 `source_pages` 均为 keep/background 页，未引用任何 reject 页。
- 图表类页面（3/8/9/10/11/12/13/14/15/16/17/23/34）已全部转为 Markdown 表格，无截图引用。

## 4. 题目产出

- 共 35 题：single 18 / multi 10 / judge 7，远低于每课 50 题上限。
- 编号 q-u-030-001 ~ q-u-030-035，连续无缺号；每知识点 ≤ 2 题（实际最大 2 题）。
- 全部题目仅关联 keep + objective 知识点；background 条目（kb-u-030-018 慢查询排查维度）未出题。
- 单选题与多选题均 ≥4 个选项且带 `A. ` 前缀；多选题答案为字母数组；判断题选项为 ["正确","错误"]。

## 5. 剔除与隔离说明

- 界面截图类（29/38/39）无一般性理论结论，整页 reject。
- 操作步骤类（30/31/32/33/35/36/40/41/42）为点击路径、命令与界面字段，按 OPERATION_STEPS reject。
- 环境配置类（18/19/21/22/44）为硬件规格、组件分布与告警策略配置，按 ENV_CONFIG reject。
- 时效事实（24 生产规模、4/5 页的产品演进时间线与投产套数）不作为知识点证据。
- 混合页（9/23/34/43/45）只抽取有原文证据的理论部分，操作与界面部分按对应枚举剔除。
- 无 review 页：全部页面文字在 2×2 网格与原图复核下均可辨识，证据充分。

## 6. 自检

```
python3 scripts/validate.py --unit u-030
```

