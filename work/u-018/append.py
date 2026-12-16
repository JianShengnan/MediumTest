#!/usr/bin/env python3
"""增量落盘助手：admission -> jsonl 追加；知识点/题目 -> JSON 数组追加。

用法（每批读图后立即调用）：
  python3 work/u-018/append.py adm < pages.json 的 json 数组
  python3 work/u-018/append.py kb  < 知识点对象数组
  python3 work/u-018/append.py q   < 题目对象数组
"""
import json, os, sys

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)
UNIT = 'u-018'
WORK = f'work/{UNIT}'

def main():
    mode = sys.argv[1]
    data = json.load(sys.stdin)
    if mode == 'adm':
        os.makedirs('admission', exist_ok=True)
        p = f'admission/{UNIT}.jsonl'
        with open(p, 'a', encoding='utf-8') as f:
            for r in data:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print(f'admission += {len(data)}')
        return
    name = {'kb': 'kb_draft.json', 'q': 'q_draft.json'}[mode]
    p = os.path.join(WORK, name)
    cur = []
    if os.path.exists(p):
        cur = json.load(open(p, encoding='utf-8'))
    cur += data
    os.makedirs(WORK, exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(cur, f, ensure_ascii=False, indent=1)
    print(f'{name} 现有 {len(cur)} 条（本次 +{len(data)}）')

if __name__ == '__main__':
    main()
