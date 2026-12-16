#!/usr/bin/env python3
"""u-011（初级/19-项目管理知识体系指南，169页）产出构建脚本。
数据来源：work/u-011/admission 已定稿的 admission/u-011.jsonl、kb_draft.json、q_draft.json。
运行：python3 work/u-011/build_outputs.py
"""
import json, os, collections

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-011'
LEVEL = '初级'
COURSE = '项目管理知识体系指南'
PDF = 'pdfs/初级/19-项目管理知识体系指南.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'


def main():
    adm = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
    adm.sort(key=lambda r: r['page'])
    kbs = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
    qs = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))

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
    lines = [f'# {UNIT} {LEVEL}/19-项目管理知识体系指南（169 页）判定笔记', '',
             '来源：work/u-011/pages/pNNN.jpg 逐页视觉复核（2×2 网格 + 关键页单页复核）；页码以图上黄标 Pn 为准。', '',
             '| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for r in adm:
        note = r.get('reason', '').replace('|', '/')
        if r.get('reject_reason'):
            note = f"[{r['reject_reason']}] {note}"
        lines.append(f"| {r['page']} | {r['page_class']} | {r['disposition']} | {note} |")
    lines += ['', f"页判定汇总：keep {cnt.get('keep',0)} / background {cnt.get('background',0)} / reject {cnt.get('reject',0)} / review {cnt.get('review',0)}。", '',
              f'知识点 {len(kbs)} 条（objective {sum(1 for k in kbs if k["examability"]=="objective")}，background {sum(1 for k in kbs if k["examability"]=="background")}）。', '',
              f"题目 {len(qs)} 道（single {tcnt.get('single',0)} / multi {tcnt.get('multi',0)} / judge {tcnt.get('judge',0)}），已达每课 50 题上限。", '']
    open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'{UNIT}: admission {len(adm)} 页, 知识点 {len(kbs)} 条, 题目 {len(qs)} 道')


if __name__ == '__main__':
    main()
