import json,sys,os
ROOT='/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)
MODE=sys.argv[1]
data=json.load(sys.stdin)
if MODE=='adm':
    with open('admission/u-058.jsonl','a',encoding='utf-8') as f:
        for r in data: f.write(json.dumps(r,ensure_ascii=False)+'\n')
elif MODE=='kb':
    p='work/u-058/kb_draft.json'
    cur=json.load(open(p,encoding='utf-8')) if os.path.exists(p) else []
    cur+=data; json.dump(cur,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
elif MODE=='q':
    p='work/u-058/q_draft.json'
    cur=json.load(open(p,encoding='utf-8')) if os.path.exists(p) else []
    cur+=data; json.dump(cur,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok',len(data))
