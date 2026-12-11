# 中级认证考试知识点 → 题库生产仓库

把 106 个培训课件 PDF（去重后 64 门唯一课程、4856 页）转化为**可溯源的知识点库**与**客观题库**（单选/多选/判断），最终导出静态刷题网站 / 考试宝 / Anki 三端。

**统一原则：仓库即合约。** 所有人（以及所有 AI 工具）遵循同一套规范与校验，产出不合格就进不了主干。

## 仓库结构

```
├── AGENTS.md / CLAUDE.md      # AI 工具入口，指向同一份规范（exam-kb）
├── .workbuddy/skills/exam-kb/ # ★ 规范执行包（核心）
│   ├── SKILL.md               #   执行顺序与红线
│   └── references/
│       ├── admission-gate.md  #   知识点准入门禁 v1.0（keep/background/reject/review）
│       └── data-contract.md   #   知识点/题目数据契约 v1.0（字段、编号、溯源）
├── manifest.jsonl             # 106 个 PDF 的身份清单（64 抽取 / 7 真题 / 35 跳过副本）
├── tasks/shard-01..09.md      # ★ 9 份任务说明：你负责哪些课件、输出到哪
├── pdfs/{初级,中级,高级}/      # 源课件（含 重复/ 子目录，保留不派任务）
├── scripts/                   # 工具链
│   ├── build_manifest.py      #   生成 manifest
│   ├── sample_pages.py        #   全量页清单与分层抽样
│   ├── parse_golden.py        #   真题解析（350 题）
│   ├── validate.py            #   ★ 产物结构/溯源/编号校验（提交前必须全绿）
│   ├── sample_spotcheck.py    #   生成抽检样本（确定性，seed=unit_id）
│   ├── build_spotcheck_html.py#   生成人工抽检网页（大图+判定按钮）
│   ├── cross_check.py         #   交叉复核与不相同率（阈值 10%）
│   └── build_status.py        #   汇总 64 单元状态 → spotcheck/status.json
├── knowledge/<等级>/<unit>.md # 知识点产出（一人一文件）
├── questions/<等级>/<unit>.jsonl  # 题目产出（JSONL，每行一题）
├── admission/                 # 页级判定记录 + 全量页清单
├── questions/golden/          # 真题基准集（350 题，出题风格校准用）
├── spotcheck/                 # 抽检样本、抽检网页、复核结果、进度状态
├── dashboard/index.html       # 进度看板（本地/GitHub 双模式）
├── docs/                      # 计划表、冻结报告、抽检流程文档
└── .github/PULL_REQUEST_TEMPLATE.md  # PR 必填结论节
```

## 组员上手（5 步）

> **详细逐步操作（含 GitHub 登录认证、页图渲染、抽检 HTML 生成与推送）见 [`docs/全流程操作指南.md`](docs/全流程操作指南.md)**，命名规范速查表也在该文档第六节。

```bash
# 1. clone（首次需要访问权限，见下方「推送权限」）
git clone https://github.com/JianShengnan/MediumTest.git
cd MediumTest

# 2. 环境（Python 3.10+）
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 3. 读规范
#    先读 tasks/shard-XX.md（你负责哪些课件）
#    再读 .workbuddy/skills/exam-kb/SKILL.md 与 references/ 两份规范

# 4. 产出：knowledge/<等级>/<unit_id>.md + questions/<等级>/<unit_id>.jsonl
#    自检（必须全绿再提交）：
python3 scripts/validate.py --unit <unit_id>

# 5. 一个课件 = 一个分支 = 一个 PR，分支名 shard-<份>/<unit_id>
git checkout -b shard-03/u-018
```

PR 标题约定：`extract: <unit_id>`；合并前在 PR 模板填完自检清单。**不要动其他单元的文件。**

## 抽检与交叉复核（抽取合并后进行）

1. 脚本自动生成抽检样本与网页（选题零人工）：
   `sample_spotcheck.py --unit <id>` → `build_spotcheck_html.py --unit <id>`
2. 分片负责人打开 `spotcheck/pages/<id>.html` 逐条判定（通过/不通过/存疑），导出结果 JSON；
3. **提交 PR 时同步推送复核进度**（结果 JSON + 模板「首轮复核结论」节）；
4. 任务负责人分配第二复核人对同一样本独立判定 → `cross_check.py --unit <id>` 算不相同率（阈值 10%）；
5. 详细口径见 `docs/抽检与交叉复核流程.md`；进度总览看 `dashboard/index.html`（本地模式开箱即用）。

## 硬性红线

- 每条知识点、每道题必须可溯源（PDF + 页码 + 证据关键词），`validate.py` 硬校验；
- 操作截图、点击路径、字段填写类内容不出题（门禁 v1.0）；
- 题型仅单选/多选/判断；干扰项取自同课程易错点，禁止显然错误选项；
- `重复/` 目录与 35 个 skip 副本不抽取、不移动、不删除；
- 判定阈值与规范已冻结（v1.0），修改规范必须先提 issue 升版本。
