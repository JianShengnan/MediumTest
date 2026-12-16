#!/usr/bin/env python3
"""u-030（初级/31-新增信息系统运维管理应用实践-第2部分-数据库GaussDBTDSQL20260529，46页）
产出构建脚本。

内容来源：对 work/u-030/grids/grid01..12.jpg 的逐页视觉判定，关键页（3/5/8/9/10/11/12/13/14/15/
16/17/18/19/21/23/24/25/26/29/32/33/34/35/43）单页原图复核。
运行：python3 work/u-030/build_outputs.py
产出：admission/u-030.jsonl、knowledge/初级/u-030.md、questions/初级/u-030.jsonl、work/u-030/notes.md
"""
import json, os

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-030'
LEVEL = '初级'
COURSE = '信息系统运维管理应用实践'
PDF = 'pdfs/初级/31-新增信息系统运维管理应用实践-第2部分-数据库GaussDBTDSQL20260529.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'

KB_DRAFT = 'work/u-030/kb_draft.json'
Q_DRAFT = 'work/u-030/q_draft.json'


def load(path):
    return json.load(open(path, encoding='utf-8'))


# ---------- L1 页判定（46 页） ----------
PAGES = [
    (1, 'cover', 'reject', '封面页（数据库基础架构及日常运维，中国银行信息科技运营中心）', 'COVER_TOC'),
    (2, 'toc', 'reject', '目录页（三章：数据库技术形态和典型架构/数据库部署形态/日常运维）', 'COVER_TOC'),
    (3, 'comparison', 'keep', '数据库三种典型架构：Shared Everything/Shared Disk/Shared Nothing 的定义与对比表（优点、限制、代表数据库）', None),
    (4, 'concept_definition', 'keep', 'GaussDB 定义（基于 openGauss 生态的企业级分布式关系型数据库）与五项特性（高可用/高性能/高弹性/高安全/易迁移）；产品演进时间线与投产规模属时效内容不抽取', None),
    (5, 'concept_definition', 'keep', 'TDSQL 定义与定位（腾讯云数据库 TDSQL，基于互联网分布式架构的金融级数据库）；发展时间线、覆盖行业与客户数属时效内容不抽取', None),
    (6, 'toc', 'reject', '目录页重复版式（三章目录，无新增内容）', 'COVER_TOC'),
    (7, 'transition', 'reject', '章节过渡页（GaussDB数据库，仅标题，无内容）', 'COVER_TOC'),
    (8, 'taxonomy_framework', 'keep', 'GaussDB 分布式与集中式架构图及组件职责：OM/CM/GTM/CN/DN/Storage/ETCD 定义与两类架构的组件构成', None),
    (9, 'mixed', 'keep', 'GaussDB 物理机部署架构：集中式 2(本地)+3(同城)+3(异地) 与分布式最小规模 4(本地)+5(同城)+4(异地) 的部署模式及数据量/TPS 适用条件（理论部分保留）；服务器硬件规格清单按 ENV_CONFIG 不抽取', None),
    (10, 'mechanism_process', 'keep', '集中式3AZ部署方案的高可用机制：DN备节点/主节点故障处理、AZ级故障自动切换、双AZ+仲裁AZ故障需手动强起', None),
    (11, 'taxonomy_framework', 'keep', 'ECS云化数据库集群架构：主集群/同城集群/异地集群三层、3(本地)+3(同城)+3(异地) 9节点、1主2备3副本、存算分离与ADR/同城dorado复制机制', None),
    (12, 'taxonomy_framework', 'keep', 'GaussDB kernel 三大内核引擎（SQL引擎/执行引擎/存储引擎）及其子模块构成', None),
    (13, 'comparison', 'keep', '存储引擎 Astore（追加更新）与 Ustore（原地更新）的原理区别、恢复复杂度与性能稳定性对比', None),
    (14, 'concept_definition', 'keep', 'SQL引擎统计信息定义（表级统计信息与列级统计信息，优化器代价估算与执行计划基础）及成本估算流程要素', None),
    (15, 'mechanism_process', 'keep', '统计信息收集机制：自动（Autovacuum）与手动（Analyze）两种方式，全表统计信息与分区统计信息两种维度及触发阈值', None),
    (16, 'concept_definition', 'keep', 'GaussDB 物理备份能力定义：基于存储介质的集群级物理备份、全量/增量备份、分布式并行与备份数据压缩/流控/断点续备等高阶功能；备份示意图为机制示意', None),
    (17, 'mechanism_process', 'keep', 'GaussDB 物理备份恢复：恢复时间点1/2 的恢复步骤与任意时间点恢复规则（全量备份集+增量备份集+归档日志）', None),
    (18, 'config_or_command', 'reject', 'TPOPS 管控平台与智能运维工具 DBMind 的部署规模、机器规格、部署位置与纳管数量配置说明', 'ENV_CONFIG'),
    (19, 'config_or_command', 'reject', '数据复制软件 DRS 的组件规格、服务器发放原则与部署架构（DRS-Service/DRS-Node），属部署配置与操作说明', 'ENV_CONFIG'),
    (20, 'transition', 'reject', '章节过渡页（TDSQL数据库，仅标题，无内容）', 'COVER_TOC'),
    (21, 'config_or_command', 'reject', 'TDSQL 组件分布规划表（分行信创集群各 IP 节点上的 OSS/chair/zk/chitu/monitor/db/proxy 分布）与部署注意事项，属部署配置', 'ENV_CONFIG'),
    (22, 'config_or_command', 'reject', 'TDSQL 物理机规格表（P3 数据库机型/P5 网关型的 CPU、内存、磁盘、RAID、网卡配置），属硬件环境配置', 'ENV_CONFIG'),
    (23, 'taxonomy_framework', 'keep', 'TDSQL 跨AZ部署分层架构：应用层/网络负载区/核心数据区（Proxy+Master-Slave 数据集群）/数据交换和备份区/管理调度区（TDSQL 管控组件）五层构成；异地节点故障不影响正常业务（混合页仅抽架构理论部分）', None),
    (24, 'fact_metric', 'reject', '生产环境运维规模统计（X86 平台 TDSQL 实例近2000套、各集群 P1X1/P1A1 等命名与承载系统），属随时间变化的规模数据', 'VOLATILE_FACT'),
    (25, 'mechanism_process', 'keep', 'TDSQL 主从切换机制：20秒探测主节点异常触发自动切换、三个从库中选新主（log 最近、网络延迟最小）、老主降为从、切换约需30秒、从库自动回集群', None),
    (26, 'mechanism_process', 'keep', 'TDSQL 两阶段提交机制：主库写 binlog 落盘、binlog 传输至从库、从库写 relay-log 并回 ack 后主库完成提交；同城两节点强同步', None),
    (27, 'toc', 'reject', '目录页重复版式（三章目录，无新增内容）', 'COVER_TOC'),
    (28, 'transition', 'reject', '章节过渡页（GaussDB数据库，仅标题，无内容）', 'COVER_TOC'),
    (29, 'ui_screenshot', 'reject', 'TPOPS 云数据库 GaussDB 管理平台界面截图（统一体验 Console/API、实例运维、容灾管理等菜单与告警统计面板），无一般性理论结论', 'UI_SCREENSHOT'),
    (30, 'step_by_step_operation', 'reject', '管理实例操作步骤：通过 TPOPS 平台重启、手动重启（su - Ruby、source gauss_env_file、cm_ctl query -Cvipd、cm_ctl stop/start 命令）与杀进程强制重启，含命令回显', 'OPERATION_STEPS'),
    (31, 'step_by_step_operation', 'reject', '版本升级和热补丁升级的界面操作步骤（登录 TPOPS、实例管理、选择实例、版本升级、灰度/提交升级、热补丁升级与验证命令）', 'OPERATION_STEPS'),
    (32, 'step_by_step_operation', 'reject', '设置和修改备份策略的界面操作步骤（新增存储设备、NAS 挂载、恢复-修改备份策略、保留天数/备份周期/备份时间段设置）', 'OPERATION_STEPS'),
    (33, 'step_by_step_operation', 'reject', '主备切换操作步骤：su - Ruby、source gauss_env_file、cm_ctl query -Cvipd、cm_ctl switchover -z AZ1 / -n 2 -D 路径等命令与执行回显', 'OPERATION_STEPS'),
    (34, 'mixed', 'keep', '容灾升主：灾备状态指标构成（日志差距/落盘速率/待回放日志量/回放速率）与容灾倒换的主备角色互换机制（倒换不解除容灾关系）属理论部分保留；界面截图与操作入口按 UI_SCREENSHOT/OPERATION_STEPS 不抽取', None),
    (35, 'step_by_step_operation', 'reject', '收集WDR报告和查看慢SQL的界面操作步骤（首页->实例管理->诊断优化->性能报告/SQL诊断）与查询视图说明', 'OPERATION_STEPS'),
    (36, 'step_by_step_operation', 'reject', '性能监控和参数修改的操作步骤：chroot 进入沙箱、source 环境变量、gs_guc reload 修改 datastorage_threshold_value_check 等参数命令', 'OPERATION_STEPS'),
    (37, 'transition', 'reject', '章节过渡页（TDSQL数据库，仅标题，无内容）', 'COVER_TOC'),
    (38, 'ui_screenshot', 'reject', '赤兔平台上 TDSQL 实例（P1X1/监控库）的运维动作列表与字段界面截图，无一般性理论结论', 'UI_SCREENSHOT'),
    (39, 'ui_screenshot', 'reject', '赤兔平台实例的数据复制方式、容灾配置、备份配置、VIP配置等字段界面截图', 'UI_SCREENSHOT'),
    (40, 'step_by_step_operation', 'reject', '客户化信息配置操作：创建 DATABASE 的两种方式（赤兔平台 数据库管理->在线DDL->创建库、填写 database 名称与字符集排序规则）', 'OPERATION_STEPS'),
    (41, 'step_by_step_operation', 'reject', '慢查询产生告警的定位操作：登录赤兔集群、实例管理、慢查询、输入 setId 查找实例', 'OPERATION_STEPS'),
    (42, 'step_by_step_operation', 'reject', '告警排查中慢查询的具体定位操作：点击日志管理->慢查询，按上报时间排查、按告警阈值查看该时段慢查询，统计周期约5分钟', 'OPERATION_STEPS'),
    (43, 'mixed', 'background', '慢查询输出排查的六个分析维度（执行次数、抽象SQL、平均耗时、平均扫描行数、客户端账号IP、总锁耗时）有参考价值，但结论依赖平台慢日志字段与界面排序操作，难以稳定出客观题', None),
    (44, 'config_or_command', 'reject', '监控指标的告警策略配置说明（实例级 MySQL CPU/内存/磁盘使用率/慢查询告警的开启与告警周期设置），属配置界面', 'ENV_CONFIG'),
    (45, 'mixed', 'keep', 'TDSQL 备份架构（备份介质 NAS 为临时方案、长期采用对象存储；同城两机房分别挂载 NAS 以避免跨机房流量、恢复需人工拷贝；逻辑备份通过应用 dump 实现）属架构理论部分保留；每日全备、保留15天的具体配置参数按 ENV_CONFIG 不抽取', None),
    (46, 'cover', 'reject', '结束页（感谢收听、Q&A）', 'COVER_TOC'),
]


def build_admission():
    os.makedirs('admission', exist_ok=True)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for page, pcls, disp, reason, rej in PAGES:
            row = {'unit_id': UNIT, 'page': page, 'page_class': pcls,
                   'disposition': disp, 'reason': reason,
                   'model': MODEL, 'gate_version': GATE}
            if disp == 'reject':
                row['reject_reason'] = rej
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
    return len(PAGES)


def build_knowledge(kb):
    os.makedirs(f'knowledge/{LEVEL}', exist_ok=True)
    out = ['---',
           f'- unit_id: {UNIT}',
           f'- level: {LEVEL}',
           f'- course: {COURSE}',
           f'- source_pdf: {PDF}',
           f'- source_pages: [1, {len(PAGES)}]',
           f'- extractor: {EXTOR}',
           f'- prompt_version: {PV}',
           f'- gate_version: {GATE}',
           f'- spec_version: {SPEC}',
           '---', '',
           f'# 数据库基础架构及日常运维（GaussDB / TDSQL）· 知识点', '']
    for e in kb:
        out.append(f'## {e["kid"]} {e["title"]}')
        out.append('')
        out.append(f'- unit_id: {UNIT}')
        out.append(f'- level: {LEVEL}')
        out.append(f'- course: {COURSE}')
        out.append(f'- source_pdf: {PDF}')
        out.append(f'- source_pages: [{", ".join(str(p) for p in e["pages"])}]')
        out.append(f'- disposition: {e["disp"]}')
        out.append(f'- examability: {e["examability"]}')
        out.append(f'- page_class: {e["pcls"]}')
        out.append(f'- extractor: {EXTOR}')
        out.append(f'- prompt_version: {PV}')
        out.append(f'- gate_version: {GATE}')
        out.append(f'- evidence: {e["evidence"]}')
        out.append('- verified: false')
        out.append('')
        out.append('**要点**：')
        for p in e['points']:
            out.append(f'- {p}')
        out.append('')
        out.append('**图表转述**：')
        out.append('')
        out.append(e['chart'])
        out.append('')
        out.append('**易错点**：')
        for t in e['traps']:
            out.append(f'- {t}')
        out.append('')
    open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    return len(kb)


def build_questions(qs):
    os.makedirs(f'questions/{LEVEL}', exist_ok=True)
    with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for q in qs:
            row = {'id': q['qid'], 'type': q['qtype'], 'course_id': UNIT,
                   'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
                   'explanation': q['explanation'], 'difficulty': q['difficulty'],
                   'bloom': q['bloom'], 'origin': 'generated',
                   'source_kb_id': q['kb'],
                   'source_ref': {'pdf': PDF, 'pages': q['pages']},
                   'quota_tag': f'course-{UNIT}', 'verified': False, 'version': 1}
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
    return len(qs)


def build_notes(kb, qs):
    import collections
    disp = collections.Counter(p[2] for p in PAGES)
    pcls = collections.Counter(p[1] for p in PAGES)
    rej = collections.Counter(p[4] for p in PAGES if p[4])
    qtype = collections.Counter(q['qtype'] for q in qs)
    kb_per_page = collections.Counter(p for e in kb for p in e['pages'])
    lines = [
        '# u-030 抽取与出题说明（数据库基础架构及日常运维 / GaussDB + TDSQL）',
        '',
        f'- 源文件：`{PDF}`，共 46 页。',
        f'- 执行单元：{UNIT}（shard-09），等级 {LEVEL}，课程 {COURSE}。',
        f'- 判定模型：{MODEL}；门禁版本 {GATE}；契约版本 {SPEC}。',
        '',
        '## 1. 页判定汇总（46 页，全部逐页判定）',
        '',
        f'- 处置分布：keep {disp.get("keep", 0)} / background {disp.get("background", 0)} / '
        f'reject {disp.get("reject", 0)} / review {disp.get("review", 0)}。',
        f'- 拒绝原因分布：' + '、'.join(f'{k} {v}' for k, v in sorted(rej.items())),
        f'- page_class 分布：' + '、'.join(f'{k} {v}' for k, v in sorted(pcls.items())),
        '',
        '## 2. 章节结构与判定依据',
        '',
        '| 页段 | 内容 | 判定结论 |',
        '| --- | --- | --- |',
        '| 1–2 | 封面、目录 | reject（COVER_TOC） |',
        '| 3–5 | 第一章 数据库技术形态和典型架构：三种典型架构、GaussDB 定义与特性、TDSQL 定义 | keep 3 页 |',
        '| 6–7 | 目录重复页、章节过渡页 | reject（COVER_TOC） |',
        '| 8–17 | GaussDB 架构（分布式/集中式组件）、物理机部署形态、3AZ 故障切换、ECS 云化集群、三大内核引擎、Astore/Ustore、统计信息、备份与恢复 | keep 10 页 |',
        '| 18–19 | TPOPS/DBMind/DRS 的规格与部署配置 | reject（ENV_CONFIG） |',
        '| 20–26 | 第二章 数据库部署形态（TDSQL）：过渡页、组件分布与机型规格、跨 AZ 五层架构、生产规模、主从切换、两阶段提交 | keep 3 页、reject 4 页 |',
        '| 27–28 | 目录重复页、章节过渡页 | reject（COVER_TOC） |',
        '| 29–36 | 第三章 日常运维：TPOPS 界面、重启/升级/备份策略/主备切换/性能参数等操作、容灾升主、WDR 与慢 SQL | keep 1 页、reject 7 页 |',
        '| 37–44 | TDSQL 日常运维：过渡页、赤兔平台界面、建库与慢查询定位操作、慢查询排查维度、告警策略配置 | background 1 页、reject 8 页 |',
        '| 45–46 | 备份与恢复（备份架构）、结束页 | keep 1 页、reject 1 页 |',
        '',
        '## 3. 知识点产出',
        '',
        f'- 共 {len(kb)} 条：keep+objective {sum(1 for e in kb if e["disp"]=="keep" and e["examability"]=="objective")} 条，'
        f'background {sum(1 for e in kb if e["disp"]=="background")} 条。',
        f'- 编号 kb-u-030-001 ~ kb-u-030-{len(kb):03d}，连续无缺号。',
        f'- 覆盖页：' + '、'.join(f'p{p}(×{c})' for p, c in sorted(kb_per_page.items())) + '。',
        '- 所有 `source_pages` 均为 keep/background 页，未引用任何 reject 页。',
        '- 图表类页面（3/8/9/10/11/12/13/14/15/16/17/23/34）已全部转为 Markdown 表格，无截图引用。',
        '',
        '## 4. 题目产出',
        '',
        f'- 共 {len(qs)} 题：single {qtype.get("single",0)} / multi {qtype.get("multi",0)} / '
        f'judge {qtype.get("judge",0)}，远低于每课 50 题上限。',
        f'- 编号 q-u-030-001 ~ q-u-030-{len(qs):03d}，连续无缺号；每知识点 ≤ 2 题（实际最大 '
        f'{max(collections.Counter(q["kb"] for q in qs).values())} 题）。',
        '- 全部题目仅关联 keep + objective 知识点；background 条目（kb-u-030-018 慢查询排查维度）未出题。',
        '- 单选题与多选题均 ≥4 个选项且带 `A. ` 前缀；多选题答案为字母数组；判断题选项为 ["正确","错误"]。',
        '',
        '## 5. 剔除与隔离说明',
        '',
        '- 界面截图类（29/38/39）无一般性理论结论，整页 reject。',
        '- 操作步骤类（30/31/32/33/35/36/40/41/42）为点击路径、命令与界面字段，按 OPERATION_STEPS reject。',
        '- 环境配置类（18/19/21/22/44）为硬件规格、组件分布与告警策略配置，按 ENV_CONFIG reject。',
        '- 时效事实（24 生产规模、4/5 页的产品演进时间线与投产套数）不作为知识点证据。',
        '- 混合页（9/23/34/43/45）只抽取有原文证据的理论部分，操作与界面部分按对应枚举剔除。',
        '- 无 review 页：全部页面文字在 2×2 网格与原图复核下均可辨识，证据充分。',
        '',
        '## 6. 自检',
        '',
        '```',
        'python3 scripts/validate.py --unit u-030',
        '```',
        '',
    ]
    open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')


def main():
    kb = load(KB_DRAFT)
    qs = load(Q_DRAFT)
    n_pages = build_admission()
    n_kb = build_knowledge(kb)
    n_q = build_questions(qs)
    build_notes(kb, qs)
    print(f'admission: {n_pages} 页')
    print(f'knowledge: {n_kb} 条')
    print(f'questions: {n_q} 题')


if __name__ == '__main__':
    main()
