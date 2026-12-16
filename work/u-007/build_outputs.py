#!/usr/bin/env python3
"""u-007（初级/15-数据共享与赋能，60页）产出构建脚本。
数据来源：work/u-007/kb_draft.json（知识点草稿）、work/u-007/q_draft.json（题目草稿）、
work/u-007/admission_rows.json（49-60 页补充判定）。
运行：python3 work/u-007/build_outputs.py
"""
import json, os, collections

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-007'
LEVEL = '初级'
COURSE = '数据共享与赋能'
PDF = 'pdfs/初级/15-数据共享与赋能.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'

# 49-60 页补充判定（前 48 页由 subagent 已写入 admission/u-007.jsonl）
TAIL_PAGES = [
    (49, 'mixed', 'keep', '案例一标签中心：基于“三横两纵”数据架构以客户为中心构建标签资产，平台能力含标签设计、标签上线、投产使用及后期管理', None),
    (50, 'mixed', 'background', '案例二中小微企业资金流信用信息共享平台：建设背景（人民银行征信中心建设运维，2024年10月25日上线试运行）与系统架构，属案例背景', None),
    (51, 'taxonomy_framework', 'keep', '案例二平台能力：通过共享银行结算账户资金流动统计信息，建立中小微企业信用信息互联互通机制；系统分展现层/交互层/业务层/服务层/数据层/基础层', None),
    (52, 'mixed', 'background', '案例二数据赋能的意义（共享性、普惠性、释放数据价值）与系统架构，属案例意义陈述', None),
    (53, 'mixed', 'background', '案例二数据赋能意义续：改善金融机构信息资源配置禀赋不均、推动降低融资成本，属案例意义陈述', None),
    (54, 'taxonomy_framework', 'keep', '案例三监管“一表通”平台目标：指标层/维度汇总层/轻度汇总宽表/维度明细层/数据聚合宽表/资源层的数据分层与一套明细化标准化数据体系', None),
    (55, 'taxonomy_framework', 'keep', '案例三建设成果：机构端与监管可信区组成，监管可信区内部基于资源层周期性加工中间层数据、开展制度转换并向监管总局/省局提供数据服务', None),
    (56, 'mechanism_process', 'keep', '案例三分支机构推广：已完成向36家省分行推广并完成总行可信区接入，支持总、分行探索一表通数据应用', None),
    (57, 'other', 'reject', '本章小结页：三个案例要点回顾，纯导航性总结，不产出新知识点', 'COVER_TOC'),
    (58, 'toc', 'reject', '目录页（课程背景/数据管理现状/数据赋能平台支撑/应用建设案例/未来展望）', 'COVER_TOC'),
    (59, 'principle_policy', 'keep', '未来展望三条：数据赋能能力持续提升（融合人工智能、大数据分析、区块链）、数据治理水平不断提升（数据质量管理、标准统一、安全合规）、应用场景不断拓展', None),
    (60, 'transition', 'reject', '致谢页（感谢聆听！金融科技部）', 'COVER_TOC'),
]

TAIL_KBS = [
    dict(kid='kb-u-007-022', title='标签中心的目标与平台能力',
         pages=[49], pcls='mixed', disp='keep', examability='objective',
         points='标签中心建设的总体目标是，基于“三横两纵”数据架构，以客户为中心，不断丰富我行的数据标签资产，夯实我行数据赋能基础。平台能力方面，为进一步推动“业数技”深度融合的敏捷机制建设，支持总分行用户快速上线标签。标签中心系统建设敏捷的配置功能，分析师可以自主开发和配置标签，更好支持业务发展，具体包括标签设计、标签上线、投产使用及后期管理三个环节。',
         chart='| 维度 | 内容 |\n| --- | --- |\n| 总体目标 | 基于“三横两纵”数据架构，以客户为中心，丰富数据标签资产，夯实数据赋能基础 |\n| 平台能力 | 推动“业数技”深度融合的敏捷机制建设，支持总分行用户快速上线标签 |\n| 环节 | 标签设计、标签上线、投产使用及后期管理 |',
         traps='总体目标是“以客户为中心、丰富数据标签资产”；平台能力强调“业数技”深度融合与分析师自主配置标签。',
         evidence='第49页“案例一：标签中心”：总体目标与平台能力三环节。'),
    dict(kid='kb-u-007-023', title='中小微企业资金流信用信息共享平台的能力与分层架构',
         pages=[51], pcls='taxonomy_framework', disp='keep', examability='objective',
         points='平台能力方面，通过共享银行结算账户资金流动统计信息，建立中小微企业信用信息互联互通机制，为金融机构提供企业资金流信用信息报告与明细汇总等信息；企业可通过专属数据账户自主授权信息查询；平台采用严格身份验证与“信息不使用不出域”原则保障数据安全。平台系统自下而上分为基础层、数据层、服务层、业务层、交互层、展现层：基础层包括服务器IaaS、分布式开发框架T-DFF、文件抽取与加载T-DEL、信创数据库Ckeds、企业级注册中心T-BERC、批量调度引擎T-BDUSE、应用监控T-POMP；数据层包括资金流产品库、业务流程库、元数据库、源文件库、结果文件库；服务层包括错码验证、加密解密、加密、人行接口接入、连通性探测；业务层包括批量处理服务与联机应用服务；交互层包括内部服务网关与外部服务网关；展现层为WEB系统。',
         chart='| 层次 | 主要内容 |\n| --- | --- |\n| 展现层 | WEB系统 |\n| 交互层 | 内部服务网关、外部服务网关 |\n| 业务层 | 批量处理服务、联机应用服务 |\n| 服务层 | 错码验证、加密解密、加密、人行接口接入、连通性探测 |\n| 数据层 | 资金流产品库、业务流程库、元数据库、源文件库、结果文件库 |\n| 基础层 | 服务器IaaS、分布式开发框架T-DFF、文件抽取与加载T-DEL、信创数据库Ckeds、企业级注册中心T-BERC、批量调度引擎T-BDUSE、应用监控T-POMP |',
         traps='数据安全原则是“信息不使用不出域”；系统分层自下而上为基础层、数据层、服务层、业务层、交互层、展现层。',
         evidence='第51页“案例二”平台能力：业务能力描述与系统六层架构图。'),
    dict(kid='kb-u-007-024', title='监管“一表通”的平台目标与数据分层',
         pages=[54], pcls='taxonomy_framework', disp='keep', examability='objective',
         points='为提升监管数字化智能化水平，提高“五大监管”能力，推动银行机构数字化转型，金融监管总局建立了银行机构监管报表“一表通”数据标准及配套管理体系，并在部分银行和部分金融监管局开展试点，形成了“一表通”工作基本框架。平台目标是通过建立一套明细化、标准化的数据体系和汇总计算规则，将银行机构传送至监管可信区的业务明细数据汇总生成财务指标、监管指标和监管报表，大幅提升监管数据时效性，统一数据标准，实现数据间的穿透和整合，同时改变机构多头报送数据模式，减轻机构报送负担。数据分层由下至上为资源层（机构、客户、关系、财务、产品等）、维度明细层（信贷明细、存款明细、资金明细等）、维度汇总层（信贷汇总、存款汇总、资金汇总等）、指标层（共性和常用单机构指标、灵活查询），并配套轻度汇总宽表（贷款、存款、投资、同业等）与数据聚合宽表（贷款、存款、投资、同业等）。',
         chart='| 层次 | 内容 |\n| --- | --- |\n| 指标层 | 共性和常用单机构指标、灵活查询 |\n| 维度汇总层 | 信贷汇总、存款汇总、资金汇总等 |\n| 维度明细层 | 信贷明细、存款明细、资金明细等 |\n| 资源层 | 机构、客户、关系、财务、产品等 |\n| 宽表 | 轻度汇总宽表、数据聚合宽表（贷款、存款、投资、同业等） |',
         traps='“一表通”的核心是“一套明细化、标准化的数据体系和汇总计算规则”；数据分层由下至上为资源层→维度明细层→维度汇总层→指标层。',
         evidence='第54页“案例三：监管一表通”：平台目标与数据分层结构。'),
    dict(kid='kb-u-007-025', title='监管“一表通”的建设成果与推广范围',
         pages=[55, 56], pcls='mechanism_process', disp='keep', examability='objective',
         points='建设成果方面：我行“一表通”由机构端和监管可信区组成。参考监管总局发布的标准规范，机构数据进行采集、加工，将加工结果报表推送监管可信区资源层。监管可信区内部基于资源层，周期性加工中间层数据、开展制度转换，并向监管总局/省局提供文件数据服务和联机数据服务。分支机构推广方面：“一表通”已完成向36家省分行推广，我行36家省分行已完成总行可信区的接入，支持总、分行探索“一表通”数据应用。',
         chart='| 维度 | 内容 |\n| --- | --- |\n| 组成 | 机构端 + 监管可信区 |\n| 机构端职责 | 按监管标准规范采集、加工数据，将加工结果报表推送监管可信区资源层 |\n| 监管可信区职责 | 基于资源层周期性加工中间层数据、开展制度转换，向监管总局/省局提供文件数据服务与联机数据服务 |\n| 推广范围 | 已完成向36家省分行推广，36家省分行已完成总行可信区接入 |',
         traps='机构端负责采集加工并推送报表到资源层；监管可信区负责中间层加工与制度转换，并对外提供文件数据服务和联机数据服务。',
         evidence='第55页建设成果（机构端/监管可信区职责）、第56页分支机构推广范围。'),
    dict(kid='kb-u-007-026', title='数据共享与赋能的未来展望',
         pages=[59], pcls='principle_policy', disp='keep', examability='objective',
         points='数据共享与赋能是推动数字化转型和高质量发展的重要抓手。未来随着数据要素价值的不断释放，数据共享将有更广阔的发展前景，不断深化，成为推动金融数字化转型、提升服务质效、促进社会经济发展的重要力量，具体体现在三方面：①数据赋能能力持续提升：通过融合人工智能、大数据分析、区块链等前沿技术，数据在风险控制、产品创新、流程优化等方面的应用将更加深入，为业务发展注入新动能。②数据治理水平不断提升：在共享过程中，数据质量管理、标准统一、安全合规等治理能力将同步强化，为数据价值的充分挖掘奠定坚实基础。③应用场景不断拓展：随着数据基础设施的完善和应用技术的进步，数据共享将在更多业务场景中发挥作用，提升整体金融服务能力。',
         chart='| 展望方向 | 主要内容 |\n| --- | --- |\n| 数据赋能能力持续提升 | 融合人工智能、大数据分析、区块链等前沿技术，深入风险控制、产品创新、流程优化 |\n| 数据治理水平不断提升 | 数据质量管理、标准统一、安全合规等治理能力同步强化 |\n| 应用场景不断拓展 | 随数据基础设施完善与应用技术进步，在更多业务场景中发挥作用 |',
         traps='三条展望分别对应“能力”“治理”“场景”；融合的前沿技术为人工智能、大数据分析、区块链。',
         evidence='第59页“未来展望”：三条展望方向。'),
]


def load_admission():
    rows = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
    # 按页去重（保留首现），避免并发合并产生重复判定行
    dedup, seen = [], set()
    for r in rows:
        if r['page'] in seen:
            continue
        seen.add(r['page'])
        dedup.append(r)
    rows = dedup
    have = {r['page'] for r in rows}
    for page, pcls, disp, reason, rej in TAIL_PAGES:
        if page in have:
            continue
        r = {'unit_id': UNIT, 'page': page, 'page_class': pcls, 'disposition': disp,
             'reason': reason, 'model': EXTOR, 'gate_version': GATE}
        if rej:
            r['reject_reason'] = rej
        rows.append(r)
    rows.sort(key=lambda r: r['page'])
    return rows


def main():
    adm = load_admission()
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for r in adm:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')

    kbs = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
    qs_all = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))
    # 每个知识点最多 2 题；按出现顺序保留并重排连续题号
    seen_kb = collections.Counter()
    qs = []
    for q in qs_all:
        if seen_kb[q['kb']] >= 2:
            continue
        seen_kb[q['kb']] += 1
        qs.append(dict(q))
    for i, q in enumerate(qs, 1):
        q['qid'] = f'q-{UNIT}-{i:03d}'

    out = ['---',
           f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
           f'- source_pdf: {PDF}', f'- source_pages: [1, {max(r["page"] for r in adm)}]',
           f'- extractor: {EXTOR}', f'- prompt_version: {PV}',
           f'- gate_version: {GATE}', f'- spec_version: {SPEC}', '---', '',
           f'# {COURSE} · 知识点', '']
    for k in kbs:
        out += [f"## {k['kid']} {k['title']}", '',
                f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
                f'- source_pdf: {PDF}',
                '- source_pages: [' + ', '.join(str(p) for p in k['pages']) + ']',
                f"- disposition: {k['disp']}",
                f"- examability: {k['examability']}",
                f"- page_class: {k['pcls']}",
                f'- extractor: {EXTOR}', f'- prompt_version: {PV}', f'- gate_version: {GATE}',
                f"- evidence: {k['evidence']}", '- verified: false', '',
                f"**要点**：{k['points']}", '']
        if k.get('chart'):
            out += ['**图表转述**：', '', k['chart'], '']
        out += [f"**易错点**：{k['traps']}", '']
    open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip() + '\n')

    with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for q in qs:
            row = {'id': q['qid'], 'type': q['qtype'], 'course_id': UNIT, 'stem': q['stem'],
                   'options': q['options'], 'answer': q['answer'], 'explanation': q['explanation'],
                   'difficulty': q['difficulty'], 'bloom': q['bloom'], 'origin': 'generated',
                   'source_kb_id': q['kb'], 'source_ref': {'pdf': PDF, 'pages': q['pages']},
                   'verified': False, 'version': 1}
            f.write(json.dumps(row, ensure_ascii=False) + '\n')

    cnt = collections.Counter(r['disposition'] for r in adm)
    tcnt = collections.Counter(q['qtype'] for q in qs)
    lines = [f'# {UNIT} {LEVEL}/15-数据共享与赋能（60 页）判定笔记', '',
             '来源：work/u-007/pages/pNNN.jpg 逐页视觉复核（2×2 网格 + 关键页单页复核）。', '',
             '| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for r in adm:
        note = r.get('reason', '').replace('|', '/')
        if r.get('reject_reason'):
            note = f"[{r['reject_reason']}] {note}"
        lines.append(f"| {r['page']} | {r['page_class']} | {r['disposition']} | {note} |")
    lines += ['', f"页判定汇总：keep {cnt.get('keep',0)} / background {cnt.get('background',0)} / reject {cnt.get('reject',0)} / review {cnt.get('review',0)}。", '',
              f'知识点 {len(kbs)} 条（objective {sum(1 for k in kbs if k["examability"]=="objective")}，background {sum(1 for k in kbs if k["examability"]=="background")}）。', '',
              f"题目 {len(qs)} 道（single {tcnt.get('single',0)} / multi {tcnt.get('multi',0)} / judge {tcnt.get('judge',0)}）。", '']
    open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'{UNIT}: admission {len(adm)} 页, 知识点 {len(kbs)} 条, 题目 {len(qs)} 道')


if __name__ == '__main__':
    main()
