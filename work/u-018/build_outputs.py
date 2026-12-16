#!/usr/bin/env python3
"""u-018（初级/24-数据库应用与实践，112页）产出构建脚本。
内容来源：work/u-018/grids/grid01..28.jpg（2×2 网格）逐页视觉判定，关键页用 work/u-018/pages/pNNN.jpg 单页复核。
增量落盘：admission/u-018.jsonl（逐页）、work/u-018/kb_draft.json、work/u-018/q_draft.json。
运行：python3 work/u-018/build_outputs.py
产出：admission/u-018.jsonl、knowledge/初级/u-018.md、questions/初级/u-018.jsonl、work/u-018/notes.md
"""
import json, os, re

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-018'
LEVEL = '初级'
COURSE = '数据库应用与实践'
PDF = 'pdfs/初级/24-数据库应用与实践.pdf'
PAGES_TOTAL = 112
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'

# 题目上限 50：从 63 道候选中去掉 13 道与其他题语义重叠/细粒度最低的题目
DROP_STEMS = [
    'TDSQL 的核心特性包括',                      # kb-001 与单选的特性考查重叠
    '关于 TDSQL 主备复制的表述',                  # kb-004 与强同步单选重叠
    '在 TDSQL 数据库端使用 md5()',                # kb-005 与索引失效主题重叠
    'TDSQL 数据库模型设计规范要求的默认隔离级别',   # kb-008 保留多选禁止项
    '索引设计规范要求对频繁更新的字段优先建立索引',   # kb-016 与 LIKE/隐式转换失效主题重叠
    'GaussDB 中 CN 与 DN 的职责包括',              # kb-018 保留 GTM/MVCC 单选
    '按照 GaussDB 索引使用限制，通过索引查询数据的行数',  # kb-033 保留索引失效多选
    'GaussDB 中 VARCHAR(n) 在 n 最大为',           # kb-038 纯数值细节
    'GaussDB 中 BLOB 类型支持的外部存取接口为',      # kb-040 纯接口清单
    'GaussDB 的 UUID 数据类型中',                  # kb-043 纯位数记忆
    'GBase 智能索引的索引粒度为',                  # kb-065 与 GBase 其他题重叠
    'GBase 管理节点高可用机制中',                  # kb-067 纯比例记忆
    'GBase 多分片扩展策略中',                      # kb-070 纯操作过程记忆
]


def load_admission():
    rows = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
    by_page = {}
    for r in rows:
        by_page.setdefault(r['page'], r)
    assert len(by_page) == PAGES_TOTAL, f'admission 页数不足：{len(by_page)}/{PAGES_TOTAL}'
    return [by_page[p] for p in range(1, PAGES_TOTAL + 1)]


def build():
    pages = load_admission()
    rejects = {r['page'] for r in pages if r['disposition'] == 'reject'}
    nonreject = {r['page'] for r in pages if r['disposition'] != 'reject'}

    # 1) admission（按页序规范化重写）
    lines = []
    for r in pages:
        row = {'unit_id': UNIT, 'page': r['page'], 'page_class': r['page_class'],
               'disposition': r['disposition'], 'reason': r['reason'],
               'model': MODEL, 'gate_version': GATE}
        if r['disposition'] == 'reject':
            row['reject_reason'] = r['reject_reason']
        lines.append(json.dumps(row, ensure_ascii=False))
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

    # 2) 知识点
    KBS = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
    kids = [k['kid'] for k in KBS]
    assert kids == [f'kb-{UNIT}-{i:03d}' for i in range(1, len(KBS) + 1)], '知识点编号不连续'
    for k in KBS:
        assert not (set(k['pages']) & rejects), f'{k["kid"]} 命中 reject 页'
        assert set(k['pages']) <= nonreject, f'{k["kid"]} 含未判定页'
        assert k['disp'] in ('keep', 'background'), k['kid']
        assert k['examability'] in ('objective', 'background'), k['kid']
        assert k['pcls'] in ('cover', 'toc', 'transition', 'concept_definition', 'principle_policy',
                             'taxonomy_framework', 'mechanism_process', 'comparison', 'fact_metric',
                             'ui_screenshot', 'step_by_step_operation', 'config_or_command',
                             'example_dump', 'mixed', 'other'), k['kid']

    out = ['---',
           f'- unit_id: {UNIT}',
           f'- level: {LEVEL}',
           f'- course: {COURSE}',
           f'- source_pdf: {PDF}',
           f'- source_pages: [1, {PAGES_TOTAL}]',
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
    with open(kb_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')

    # 3) 题目
    QS = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))
    QS = [q for q in QS if not any(s in q['stem'] for s in DROP_STEMS)]
    obj_ids = {k['kid'] for k in KBS if k['disp'] == 'keep' and k['examability'] == 'objective'}

    # 选项轮转：避免单选答案长期集中在同一字母、多选答案长期为 ABCD
    def rotate(q, k):
        opts, ans = q['options'], q['answer']
        n = len(opts)
        if not k or n < 4:
            return opts, ans
        contents = [re.sub(r'^[A-E]\.\s*', '', o) for o in opts]
        new = [f'{chr(65 + j)}. {contents[(j + k) % n]}' for j in range(n)]
        if q['qtype'] == 'single':
            return new, chr(65 + (ord(ans) - 65 - k) % n)
        return new, sorted(chr(65 + (ord(c) - 65 - k) % n) for c in ans)

    # 多选解析里的字母引用改为选项内容引用，避免轮转后字母失配
    def delletter(q):
        opts = q['options']
        wrong = re.sub(r'^[A-E]\.\s*', '', opts[-1]) if len(opts) >= 4 else ''
        q['explanation'] = re.sub(r'(?<![A-Za-z])[A-E](?= (?:错误|相反|与原文相反|不属禁止范围|不属其中))',
                                  '「' + wrong + '」', q['explanation'])
        return q

    per_kb, q_lines = {}, []
    for i, q in enumerate(QS, 1):
        assert q['qtype'] in ('single', 'multi', 'judge')
        assert q['kb'] in obj_ids, q['kb']
        per_kb[q['kb']] = per_kb.get(q['kb'], 0) + 1
        assert per_kb[q['kb']] <= 2, f'{q["kb"]} 超过 2 题'
        if q['qtype'] == 'multi':
            q = delletter(q)
        opts, ans = rotate(q, (i - 1) % len(q['options']) if q['qtype'] != 'judge' else 0)
        if q['qtype'] == 'judge':
            assert opts == ['正确', '错误'] and ans in ('正确', '错误')
        else:
            assert len(opts) >= 4
            for j, o in enumerate(opts):
                assert o.startswith(f'{chr(65 + j)}. '), f'{q["stem"][:20]} 选项前缀错：{o[:6]}'
            if q['qtype'] == 'single':
                assert isinstance(ans, str) and 65 <= ord(ans) < 65 + len(opts)
            else:
                assert isinstance(ans, list) and all(65 <= ord(c) < 65 + len(opts) for c in ans)
                assert len(ans) < len(opts), '多选不可全选'
        assert q['bloom'] in ('remember', 'understand', 'apply', 'analyze')
        assert q['difficulty'] in (1, 2, 3)
        assert not (set(q['pages']) & rejects), q['stem'][:20]
        row = {'id': f'q-{UNIT}-{i:03d}', 'type': q['qtype'], 'course_id': UNIT, 'stem': q['stem'],
               'options': opts, 'answer': ans, 'explanation': q['explanation'],
               'difficulty': q['difficulty'], 'bloom': q['bloom'], 'origin': 'generated',
               'source_kb_id': q['kb'], 'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    assert len(q_lines) <= 50, f'题数 {len(q_lines)} 超上限'
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # 4) notes
    disp_cnt, rej_cnt, cls_cnt = {}, {}, {}
    for r in pages:
        disp_cnt[r['disposition']] = disp_cnt.get(r['disposition'], 0) + 1
        cls_cnt[r['page_class']] = cls_cnt.get(r['page_class'], 0) + 1
        if r['disposition'] == 'reject':
            rej_cnt[r['reject_reason']] = rej_cnt.get(r['reject_reason'], 0) + 1
    qtype_cnt = {}
    for l in q_lines:
        t = json.loads(l)['type']
        qtype_cnt[t] = qtype_cnt.get(t, 0) + 1
    kb_obj = sum(1 for k in KBS if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in KBS if k['disp'] == 'background')

    notes = [f'# {UNIT} {LEVEL}/24-数据库应用与实践（{PAGES_TOTAL} 页）判定笔记', '']
    notes.append(f'来源：`work/{UNIT}/grids/grid01..28.jpg` 逐页视觉复核（2×2 网格，112 页），关键页与需细读页用 `work/{UNIT}/pages/pNNN.jpg` 单页复核。')
    notes.append('')
    notes.append('## 逐页判定')
    notes.append('')
    notes.append('| 页 | page_class | 处置 | 说明 |')
    notes.append('| --- | --- | --- | --- |')
    for r in pages:
        extra = f'（{r["reject_reason"]}）' if r['disposition'] == 'reject' else ''
        notes.append(f'| {r["page"]} | {r["page_class"]} | {r["disposition"]} | {r["reason"]}{extra} |')
    notes.append('')
    notes.append('## 统计')
    notes.append('')
    notes.append(f"页判定：共 {PAGES_TOTAL} 页；keep {disp_cnt.get('keep', 0)}、background {disp_cnt.get('background', 0)}、reject {disp_cnt.get('reject', 0)}、review {disp_cnt.get('review', 0)}。")
    notes.append('')
    notes.append('reject 明细：' + '、'.join(f'{k} {v} 页' for k, v in sorted(rej_cnt.items())) + '。')
    notes.append('')
    notes.append('page_class 分布：' + '、'.join(f'{k} {v}' for k, v in sorted(cls_cnt.items(), key=lambda x: -x[1])) + '。')
    notes.append('')
    notes.append(f'知识点 {len(KBS)} 条：kb-{UNIT}-001 至 kb-{UNIT}-{len(KBS):03d}；其中 keep+objective {kb_obj} 条、background {kb_bg} 条；全部 verified=false。')
    notes.append('')
    notes.append(f"题目 {len(q_lines)} 道（上限 50）：single {qtype_cnt.get('single', 0)}、multi {qtype_cnt.get('multi', 0)}、judge {qtype_cnt.get('judge', 0)}；全部关联 keep+objective 知识点，单知识点最多 2 题。")
    notes.append('')
    notes.append('## 判定说明')
    notes.append('')
    notes.append('- 拒绝页：封面 p1、目录 p2、章节过渡 p19/p59/p93、结束页 p112 按 `COVER_TOC`；索引创建语句 p37、数据库操作语法 p85、ALTER TABLE 语法 p87 按 `OPERATION_STEPS`。')
    notes.append('- 混合页只抽理论部分：p8（Java 代码示例）、p27/p28（gsql 命令回显）、p32（建表/插入/更新/删除回显）、p88（ALTER TABLE 示例）、p92（建表语句）、p103–p111（EXPLAIN 执行计划输出）均只保留一般性结论，命令与回显不抽取。')
    notes.append('- p5 整体部署架构图（生产端/灾备端五区划分）按 background 保留，属技术部署细节，不出题。')
    notes.append('- 规格类页面（数值/字符/二进制/日期时间类型、端口表、索引结构）按 fact_metric 保留，结论稳定不随版本变化；具体版本参数（如 b_format_version）仅作限定条件记录。')
    notes.append('- 所有 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点 source_pages 与题目 source_ref 中。')
    with open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')

    print(f'admission: {len(lines)} 行；知识点: {len(KBS)} 条；题目: {len(q_lines)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
