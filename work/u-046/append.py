import json, os, sys
BASE = os.path.dirname(os.path.abspath(__file__))
UNIT = 'u-046'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'
GATE = 'admission-gate-v1.0'
PDF = 'pdfs/初级/8-机房建设、绿色效能、网络建设.pdf'

def append(admission=(), kbs=(), qs=()):
    if admission:
        with open(f'admission/{UNIT}.jsonl', 'a', encoding='utf-8') as f:
            for a in admission:
                row = {'unit_id': UNIT, 'page': a[0], 'page_class': a[1], 'disposition': a[2],
                       'reason': a[3], 'model': MODEL, 'gate_version': GATE}
                if a[2] == 'reject':
                    row['reject_reason'] = a[4]
                f.write(json.dumps(row, ensure_ascii=False) + '\n')
    for name, data in (('kb_draft.json', kbs), ('q_draft.json', qs)):
        p = os.path.join(BASE, name)
        cur = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
        cur.extend(data)
        json.dump(cur, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
