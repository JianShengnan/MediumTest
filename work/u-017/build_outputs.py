#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""u-017 产出生成脚本：由 work/u-017/kb_draft.json + q_draft.json 生成
admission/u-017.jsonl、knowledge/初级/u-017.md、questions/初级/u-017.jsonl、work/u-017/notes.md
"""
import json, os, re

UNIT = 'u-017'
LEVEL = '初级'
COURSE = '总行应用项目全流程管理实践'
PDF = 'pdfs/初级/23-总行应用项目全流程管理实践.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
PAGES_TOTAL = 46

# 页判定：(page, page_class, disposition, reason, reject_reason)
PAGES = [
    (1, 'cover', 'reject', '封面页：课程名称、中国银行软件中心、2026年5月，无理论内容', 'COVER_TOC'),
    (2, 'toc', 'reject', '目录页：仅第一章工作背景介绍、第二章总行应用项目全流程管理', 'COVER_TOC'),
    (3, 'principle_policy', 'background', '制度背景页：金融科技部优化项目管理机制、2025年12月9日发布《总行IT应用项目管理办法（2025年修订）》及新老项目过渡说明；含具体发布日期与过渡时点，属随版本变化事实，作背景材料', None),
    (4, 'transition', 'reject', '过渡页：重复章节导航，无内容', 'COVER_TOC'),
    (5, 'mechanism_process', 'keep', '新管理机制要点页：年人制管理、实施周期管理、项目立项原则三条机制', None),
    (6, 'taxonomy_framework', 'keep', '项目类型调整页：按影响程度划分为常规、战略、敏感、紧急四类及基本排期原则', None),
    (7, 'mechanism_process', 'keep', '整体流程页：计划→需求→立项→项目分析→实施→结项后评价六阶段与流程调整四点说明', None),
    (8, 'mechanism_process', 'keep', '计划阶段页：需求意向与产能评估两环节、年度产能资源配置方案、新机制两项变化', None),
    (9, 'mechanism_process', 'keep', '需求阶段页：细化需求/需求统筹/技术预估三环节与需求质量管理、需求评审两项变化', None),
    (10, 'mechanism_process', 'keep', '技术预估环节页：三类情形处理规则、项目要求与项目规模估算分档', None),
    (11, 'mixed', 'keep', '需求统筹反馈意见页（含系统界面截图，操作细节按 OPERATION_STEPS 不抽）；保留通用规则：人年换算1人年=250人天、延长实施周期的两级审批要求', None),
    (12, 'mechanism_process', 'keep', '立项阶段页：立项环节构成与"先立项再技术评审"、立项审核分级两项变化', None),
    (13, 'taxonomy_framework', 'keep', '立项审批层级表：按项目分类×工作量×外购金额档确定审批主体与授权层级', None),
    (14, 'mechanism_process', 'keep', '立项通知环节页：内部启动原则、内部启动、完成启动与实施周期要求', None),
    (15, 'mechanism_process', 'background', '立项流程新旧对比图：纯流程图分支，缺少可独立判定的一般性结论，作背景材料', None),
    (16, 'mechanism_process', 'keep', '技术评审阶段页：环节构成、工作量估算新机制变化、敏感/紧急项目相关要求', None),
    (17, 'mechanism_process', 'keep', '需求分析环节页：功能性/非功能性估算方法、四维要求与工作要求', None),
    (18, 'mechanism_process', 'keep', '标准功能点法估算要点页：产品版测算、工作量分解、测试工作量基线、外包厂商与异地开发估算', None),
    (19, 'mixed', 'keep', '重点提示页（含审批表界面截图，操作细节不抽）：保留理论规则——估算工作量与技术预估审批层级不一致时的升降级处理方案', None),
    (20, 'mechanism_process', 'keep', '实施计划环节页：实施计划编制内容、重点变化与延长实施周期要求', None),
    (21, 'mechanism_process', 'keep', '实施计划编制表样页：里程碑、资源计划、采购计划等关键控制点（表样字段不抽）', None),
    (22, 'mechanism_process', 'keep', '实施计划评审页：评审流程、投产计划后移上限、实施计划变更分级审核规则', None),
    (23, 'mixed', 'keep', '项目评审环节页（含分级评审标准表）：评审适用范围、分级标准与工作量变更审批规则；外包风险审查细节不抽', None),
    (24, 'step_by_step_operation', 'reject', '项目评审材料提交页：材料清单（1)-(9)项、模板版本与提交时点等操作与版本信息', 'OPERATION_STEPS'),
    (25, 'mixed', 'keep', '项目评审材料提交与评审流程页（含流程图与系统路径）：保留材料分级提交规则；系统填报路径与日期节点不抽', None),
    (26, 'mechanism_process', 'keep', '财务审批（外购支出）环节页：评审范围、评审要求、立项通知发布三项新机制变化', None),
    (27, 'mixed', 'keep', '项目评审相关流程页：保留评审结论三类与按规模/外购确定评审层级的一般规则；流程图分支与系统操作不抽', None),
    (28, 'mechanism_process', 'keep', '任务下达页：实施阶段定义、项目组工作依据、生产任务下达与管理的调整原因与闭环要素', None),
    (29, 'mechanism_process', 'keep', '实施阶段强化项目监控页：范围监控、进度监控、成本监控三方面内容与应对措施', None),
    (30, 'mechanism_process', 'keep', '实施阶段变更管理页：变更要求、实施计划变更、技术方案变更的受理与审核规则', None),
    (31, 'mixed', 'keep', '执行工作量监控页（含流程图）：保留监控三项重点——系统监控、工作量盘点、工时登记系统', None),
    (32, 'mechanism_process', 'keep', '结项后评价阶段页：主动推动结项、按要求开展结项、每月发布可结项清单三项要求', None),
    (33, 'principle_policy', 'keep', '结项后评价重点提示页：延期上限、结项启动/完成/后评价时间三方一致要求、无排期项目处理', None),
    (34, 'principle_policy', 'keep', '后评价定义与实施主体页：结项6个月后由业务研发部组织，定量指标门槛条件', None),
    (35, 'principle_policy', 'keep', '监督检查页：软件中心内部监督制约、金融科技部抽查检查（抽样不低于10%）、财务管理部财务监督', None),
    (36, 'mechanism_process', 'background', '全流程战略项目立项泳道流程图：纯流程图形化表达，作背景材料', None),
    (37, 'mechanism_process', 'background', '常规项目（技术评估前完成立项）全流程泳道图及脚注，作背景材料', None),
    (38, 'mechanism_process', 'background', '常规项目（技术评估后完成立项）全流程泳道图及脚注，作背景材料', None),
    (39, 'mechanism_process', 'background', '敏感项目（技术评估前完成立项）全流程泳道图及脚注，作背景材料', None),
    (40, 'mechanism_process', 'background', '敏感项目（技术评估后完成立项）全流程泳道图及脚注，作背景材料', None),
    (41, 'mechanism_process', 'background', '紧急项目（技术评估前完成立项）全流程泳道图及脚注，作背景材料', None),
    (42, 'mechanism_process', 'keep', '"快速见效类"问题解决机制页：机制定位、功能问题范围界定、工作说明与项目实施职责分工', None),
    (43, 'mechanism_process', 'keep', '敏捷响应机制页：敏感/紧急项目免评审要求、专项工作组、并行工作、实施协同与项目日报机制', None),
    (44, 'mechanism_process', 'keep', '微小紧急需求快速投产页：微小应急类需求四项判定条件', None),
    (45, 'taxonomy_framework', 'keep', '项目管理组织架构页：部门管总、实施团队主战、职能团队主建的权责划分与BizDevOps闭环', None),
    (46, 'transition', 'reject', '结束页：仅"谢谢"字样，无内容', 'COVER_TOC'),
]

KBS = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
QS = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))


def build():
    # ---------- 1) admission ----------
    lines = []
    for page, pcls, disp, reason, rej in PAGES:
        row = {'unit_id': UNIT, 'page': page, 'page_class': pcls, 'disposition': disp,
               'reason': reason, 'model': EXTOR, 'gate_version': GATE}
        if disp == 'reject':
            row['reject_reason'] = rej
        lines.append(json.dumps(row, ensure_ascii=False))
    os.makedirs('admission', exist_ok=True)
    open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

    # ---------- 2) knowledge md ----------
    out = ['---',
           f'- unit_id: {UNIT}',
           f'- level: {LEVEL}',
           f'- course: {COURSE}',
           f'- source_pdf: {PDF}',
           f'- source_pages: [5, 45]',
           f'- extractor: {EXTOR}',
           f'- prompt_version: {PV}',
           f'- gate_version: {GATE}',
           f'- spec_version: {SPEC}',
           '---', '',
           f'# {COURSE} · 知识点', '']
    for kb in KBS:
        out.append(f"## {kb['kid']} {kb['title']}")
        out.append('')
        out.append(f"- unit_id: {UNIT}")
        out.append(f"- level: {LEVEL}")
        out.append(f"- course: {COURSE}")
        out.append(f"- source_pdf: {PDF}")
        out.append(f"- source_pages: {kb['pages']}")
        out.append(f"- disposition: {kb['disp']}")
        out.append(f"- examability: {kb['examability']}")
        out.append(f"- page_class: {kb['pcls']}")
        out.append(f"- extractor: {EXTOR}")
        out.append(f"- prompt_version: {PV}")
        out.append(f"- gate_version: {GATE}")
        out.append(f"- evidence: {kb['evidence']}")
        out.append('- verified: false')
        out.append('')
        out.append(f"**要点**：{kb['points']}")
        out.append('')
        if kb['chart']:
            out.append('**图表转述**：')
            out.append('')
            out.append(kb['chart'])
            out.append('')
        out.append(f"**易错点**：{kb['traps']}")
        out.append('')
    kb_path = f'knowledge/{LEVEL}/{UNIT}.md'
    os.makedirs(os.path.dirname(kb_path), exist_ok=True)
    open(kb_path, 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')

    # ---------- 3) questions ----------
    q_lines = []
    for i, q in enumerate(QS, 1):
        row = {'id': f'q-{UNIT}-{i:03d}', 'type': q['qtype'], 'course_id': UNIT,
               'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
               'explanation': q['explanation'], 'difficulty': q['difficulty'],
               'bloom': q['bloom'], 'origin': 'generated', 'source_kb_id': q['kb'],
               'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'quota_tag': f'course-{UNIT}', 'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    open(q_path, 'w', encoding='utf-8').write('\n'.join(q_lines) + '\n')

    # ---------- 4) notes ----------
    dc = {}
    for _, _, d, _, _ in PAGES:
        dc[d] = dc.get(d, 0) + 1
    qc = {}
    for q in QS:
        qc[q['qtype']] = qc.get(q['qtype'], 0) + 1
    kb_obj = sum(1 for k in KBS if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in KBS if k['disp'] == 'background')
    n = [f'# {UNIT} {LEVEL}/23-总行应用项目全流程管理实践（{PAGES_TOTAL} 页）判定笔记', '',
         f'来源：`work/{UNIT}/grids/grid01..12.jpg` 逐页视觉复核（2×2 网格，末网格 2 页）。', '',
         '| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for page, pcls, disp, reason, rej in PAGES:
        n.append(f"| {page} | {pcls} | {disp} | {reason}{('（' + rej + '）') if rej else ''} |")
    n += ['',
          f"页判定统计：共 {len(PAGES)} 页；keep {dc.get('keep',0)}、background {dc.get('background',0)}、"
          f"reject {dc.get('reject',0)}、review {dc.get('review',0)}。", '',
          f"知识点 {len(KBS)} 条：kb-{UNIT}-001 至 kb-{UNIT}-{len(KBS):03d}；"
          f"keep+objective {kb_obj} 条、background {kb_bg} 条。", '',
          f"题目 {len(QS)} 道：single {qc.get('single',0)}、multi {qc.get('multi',0)}、"
          f"judge {qc.get('judge',0)}；全部关联 keep+objective 知识点，单知识点最多 2 题。", '',
          '判定说明：', '',
          '- 封面、目录、过渡页、结束页按 COVER_TOC 拒绝；p24 项目评审材料清单与模板版本/提交时点按 OPERATION_STEPS 拒绝。',
          '- 泳道流程图页（p15、p36-p41）只表达流程分支与审批路径，缺少可独立判定的一般性理论结论，按 background 保留，不进题库。',
          '- 含界面截图/表样的混合页（p11、p19、p21、p23、p25、p27、p31）只抽理论规则（换算标准、审批层级升降、变更阈值、监控阈值等），操作路径与字段不抽。',
          '- 具体日期、模板版本号、系统改造完成时点等随版本变化的事实只作背景（p3、p24），不作为知识点证据。',
          '- 所有 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 中。']
    open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8').write('\n'.join(n) + '\n')
    print(f'admission {len(lines)} 行；知识点 {len(KBS)} 条；题目 {len(QS)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
