# 认证考试知识点记忆与刷题应用 · 产品需求文档（PRD v1.0）

> **状态：历史基线，已由 [`PRD-v1.1.md`](PRD-v1.1.md) 取代（2026-12-14）。** v1.1 将前端形态改为 Web 响应式 + PWA、新增弹性布局约束、原 PDF 改为 PDF.js 页码级直达与全文浏览、新增背题模式。本文件仅保留版本演进记录，不作为实现依据。

| 项目 | 内容 |
| --- | --- |
| 文档版本 | v1.0（需求基线） |
| 日期 | 2026-12-14 |
| 上游仓库 | `中级认证考试知识点` |
| 落地目录 | `exam-app/`（本文档位于 `exam-app/docs/`，后续代码位于 `exam-app/src/`） |
| 规范依据 | `.workbuddy/skills/exam-kb/references/data-contract.md` v1.0（已冻结） |
| 文档状态 | 需求基线已确立，可直接进入技术方案设计与实现 |

---

## 1. 背景、目标与范围

### 1.1 上游资产盘点（实测口径，2026-12-14）

本应用是上游「知识点抽取与题库生产仓库」的消费端。上游资产的实际规模与字段形态构成全部需求约束的事实基础：

| 资产 | 路径 | 规模 | 关键字段 | 应用侧用途 |
| --- | --- | --- | --- | --- |
| 身份清单 | `manifest.jsonl` | 106 行：64 `extract` / 7 `golden_set` / 35 `duplicate_skip` | `path, level, role, sha256, pages, bytes, unit_id` | 课程树、PDF 元信息、内容版本校验 |
| 源课件 | `pdfs/{初级,中级,高级}/` | 抽取单元 4,856 页、446.3 MB；全部 PDF 689.7 MB | 文件本身 | 原 PDF 查看、页图生成 |
| 页级判定 | `admission/<unit_id>.jsonl`、`page_inventory.jsonl` | 页清单 4,856 行；u-034 判定 91 行（`keep` 18 / `reject` 73） | `unit_id, page, page_class, disposition, reason` | 页图加载优先级、溯源范围 |
| 知识点 | `knowledge/<等级>/<unit_id>.md` | 条目编号 `kb-<unit>-<三位序号>`；现完成 u-034 | `unit_id, level, course, source_pdf, source_pages, disposition, examability, page_class, evidence, verified, revision`，正文含要点／图表转述／易错点 | wiki 卡片内容源 |
| 生成题库 | `questions/<等级>/<unit_id>.jsonl` | u-034 共 26 题（`single` 13 / `multi` 6 / `judge` 7） | `id, type, stem, options(数组), answer, explanation, difficulty, bloom, origin, source_kb_id, source_ref{pdf,pages}, verified, version` | 刷题内容源 |
| 真题基准集 | `questions/golden/golden_raw.jsonl` | 350 题（`single` 140 / `multi` 105 / `judge` 105） | `golden_id, no, type, score, stem, options(对象), answer, explanation, course{course,chapter}, source_gid, source_pdf, problems, stem_key` | 模拟考、出题风格校准、题库内容源 |
| 页图 | `work/<unit>/pages/*.jpg` | u-034 为 91 页／5.03 MB，平均 57 KB/页 | 文件本身 | 原 PDF 查看的主通道素材 |
| 校验工具 | `scripts/validate.py` | 硬校验：编号、枚举、溯源、引用完整性、SimHash 去重 | — | 内容同步管道的准入门 |

**关键进度事实**：截至本文档日期，知识点与题目产物仅完成 u-034 一个单元，且 `verified` 全部为 `false`。依据数据契约 §4，`verified=false` 的条目不得进入最终题库导出。因此内容同步管道必须同时具备「准入过滤」与「预览／正式双包」能力，否则会出现上线空库或上线未复核内容两种偏差。

### 1.2 产品目标

把仓库中「可溯源的知识点 + 客观题库」转化为面向个人的 **记忆 → 练习 → 回溯原文 → 进度云同步** 闭环。三项可量化目标：

1. **内容可达**：任一已复核知识点，3 次点击内可回溯至原 PDF 的具体页码；任一题目 2 次点击内可回溯至其 `source_kb_id` 卡片。
2. **记忆有效**：知识点卡片按间隔重复调度，日到期复习量可配置（默认 20 张/日），到期队列不堆积超过 2 日。
3. **数据一致**：同一账号多端的记忆状态与答题记录在 30 秒内收敛，计数类指标无重复、无丢失。

### 1.3 本期范围边界

**本期交付**：wiki 卡片与间隔重复记忆、原 PDF 查看、题库内容同步管道、三种题型刷题与模拟考、账号体系与进度云同步、通用刷题特性（错题本、收藏、统计、搜索、每日计划等）。

**本期不做**：内容生产与人工复核后台（复用上游 `spotcheck/` 与 PR 流程）；社区／UGC 出题；支付与会员体系；直播课与视频内容；跨考试品类扩展（仅支持初级／中级／高级三个 `level`）。

---

## 2. 用户、角色与场景

| 角色 | 定义 | 主要权限 |
| --- | --- | --- |
| 考生（主角色） | 备考人员，使用小程序/Web 端 | 卡片记忆、刷题、查看 PDF、维护个人进度与笔记 |
| 内容维护者 | 上游仓库维护者，非终端用户角色 | 触发内容同步、切换预览／正式包、查看同步报告 |
| 游客 | 未登录访问者 | 只读浏览课程树与样例卡片、样例题，不可写进度 |

**核心用户旅程**：微信授权登录 → 选择等级与课程 → 按到期队列复习卡片 / 按章节刷题 → 答错自动进入错题本 → 点击解析中的溯源徽标跳转原 PDF 对应页核对原文 → 退出后换设备继续，进度与错题自动同步 → 查看学习报告与次日计划。

---

## 3. 术语与数据契约

### 3.1 术语表

| 术语 | 定义 |
| --- | --- |
| 单元（unit） | `manifest.jsonl` 中一个 `extract` 角色 PDF，编号 `u-001..u-064`，等价于应用侧一门课程 |
| 知识点（kb / 卡片） | 一个 `kb-<unit>-NNN` 条目，应用侧渲染为一张 wiki 卡片 |
| 题目（question） | 一个 `q-<unit>-NNN` 或 `q-golden-NNN` 条目，题型仅 `single` / `multi` / `judge` |
| 内容版本（content_version） | 一次内容同步产出的不可变内容包标识，取包内所有实体规范化序列化后的 SHA-256 前 16 位 |
| 记忆情况 | 用户对每张卡片的间隔重复状态（card_review_state） |
| 刷题情况 | 用户产生的答题事件流及其派生物（错题、收藏、统计、考试成绩） |
| 页图 | 由 PDF 逐页渲染的 JPG，用于页码级定位浏览 |

### 3.2 上游准入规则（内容同步必须遵守）

1. 仅 `manifest.role = extract` 的 64 个单元与 `golden_set` 的 7 个真题集进入内容管道；35 个 `duplicate_skip` 副本不读取、不导入。
2. 知识点仅导入 `disposition = keep` 且 `examability = objective` 且 `verified = true` 的条目；`review` / `background` 一律不导入。
3. 题目仅导入 `verified = true` 且 `source_kb_id` 存在于对应知识点文件的条目；`validate.py` 全绿是同步前置条件。
4. 题型枚举锁定为 `single` / `multi` / `judge`，出现填空、简答一律拒绝整包。
5. 每单元题目数上限 50（上游硬校验上限，应用侧作为异常告警阈值而非拒绝条件）。
6. 溯源字段 `source_pdf + source_pages + evidence` / `source_ref{pdf,pages}` 必须完整；页码超出该 PDF 实际 `pages` 视为非法。

### 3.3 字段归一化（上游差异 → 应用统一模型）

| 差异点 | 生成题 | 真题 | 应用统一口径 |
| --- | --- | --- | --- |
| 选项 | `options` 为数组，元素或含 `A. ` 前缀或为纯文本 | `options` 为对象 `{"A": "...", ...}` | 统一为 `[{key:"A", text:"..."}, ...]`，去除键名前缀，保留原始顺序 |
| 答案 | `single`/`judge` 为字符串，`multi` 为数组 | 字符串（判断为「正确」/「错误」） | 统一为 `answer_keys: string[]`；判断题按布尔语义映射 |
| 难度 | `difficulty` 1–3 | 无 | 真题默认按题型映射：`single`=2、`multi`=3、`judge`=1，标记 `difficulty_inferred=true` |
| 认知层级 | `bloom` 四枚举 | 无 | 真题默认 `remember`，标记 `bloom_inferred=true` |
| 来源 | `origin: generated` | 真题集 | 统一 `origin = source`，并保留 `source_gid` |
| 分值 | 无 | `score` | 生成题默认按 `difficulty` 映射 1/2/3 分；真题沿用 `score` |
| 课程归属 | `course_id` / `source_ref.pdf` | `course{course, chapter}` | 统一 `unit_id`；真题的 `course` 与 `chapter` 作为独立可筛选维度保留 |

归一化在内容同步管道内以纯函数实现并配套单测，禁止在客户端运行时推断。

---

## 4. 功能需求

优先级定义：**P0** = 首版必须；**P1** = 首个正式版；**P2** = 后续迭代。

### FR-1 知识点记忆（wiki 卡片）· P0

**FR-1.1 卡片内容结构**
卡片渲染上游知识点条目的全部语义：标题、`level`／`course` 归属、要点、图表转述（Markdown 表格或 Mermaid）、易错点，以及常驻的**溯源徽标**（课程名 + `source_pdf` 文件名 + `source_pages` + `evidence` 摘要）。溯源徽标为可点击元素，跳转 FR-2 的页码深链。

**FR-1.2 组织与浏览**
按 `level → unit(课程) → 卡片列表` 三级导航；支持卡片详情正反面翻转（先自测、后展开要点）；支持按课程、易错点关键词、全文搜索定位。

**FR-1.3 间隔重复调度（记忆情况的核心）**
采用 SM-2 简化版，参数在服务端配置、客户端缓存：

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `ease` | 2.5 | 初始难度系数，下限 1.3 |
| 首次 / 第二次间隔 | 1 天 / 6 天 | 之后 `interval = round(prev_interval × ease)` |
| 反馈四档 | 忘记 / 模糊 / 记得 / 简单 | 分别对应 `ease` 调整 −0.20 / −0.15 / 0 / +0.15；「忘记」重置 `interval=1` 且 `lapses+1` |
| 每日新卡上限 | 20 张 | 与每日复习上限 20 张独立计数 |
| 到期判定 | `due_at <= 当日 23:59:59（Asia/Shanghai）` | 时区固定，不随设备时区变化 |

到期队列按 `due_at` 升序，同日内按 `lapses` 降序（错误多的优先）。

**FR-1.4 双向关联**
卡片详情展示由 `source_kb_id` 反查的关联题目列表（可一键进入专项练习）；题目解析展示 `source_kb_id` 卡片入口。

**FR-1.5 个人标注**
卡片支持收藏与自由文本笔记，笔记随 FR-5 同步。

**验收标准**
- u-034 的 28 条知识点条目可完整渲染，图表转述表格不丢失行；溯源徽标显示的页码与 `source_pages` 逐项一致。
- 对同一卡片连续提交「记得」反馈，按上表间隔公式计算的 `due_at` 与纯函数单测结果一致，误差 0 天。
- 到期队列在同一账号双端拉取结果完全一致。

### FR-2 原 PDF 查看 · P0

**FR-2.1 双通道设计（本期采用）**
- **主通道 = 页图浏览**：按 `unit_id + page` 加载对应 JPG，支持页码输入跳转、缩放、连续翻页、当前页高亮。理由：需精确到 `source_pages` 页码定位，且页图平均仅 57 KB，可按需加载。
- **辅助通道 = 原 PDF 打开／下载**：提供「打开完整 PDF」入口。小程序环境下 `wx.openDocument` 需先 `downloadFile` 至本地且无法精确定位到指定页，因此不承担溯源定位职责，仅作全文查阅。

**FR-2.2 页码深链**
统一深链 `/pdf/<unit_id>?page=<n>&from=<kb_id|q_id>`，入口覆盖三处：卡片溯源徽标、题目解析、错题本详情。深链必须校验 `1 <= page <= manifest.pages`，越界给出明确提示并回退到首页。

**FR-2.3 体积与加载口径**
- 全量页图估算 `4,856 × 57 KB ≈ 277 MB`；按 u-034 观测的 `keep` 页占比约 20%，优先生成约 1,000 页 ≈ 57 MB；其余页按需补生成。
- 客户端按单元懒加载，单单元平均 `4,856 / 64 ≈ 76` 页 ≈ 4.3 MB；不随应用安装包分发。
- 原 PDF 平均 `446.3 MB / 64 ≈ 7.0 MB`，仅在用户主动触发时下载，并展示文件大小提示。

**验收标准**
- 从任一卡片点击溯源徽标，目标页图在 1 秒内首屏可见（WiFi 环境 P95）。
- 深链页码越界、页图缺失、PDF 下载失败三类异常均有独立可读提示与重试入口。

### FR-3 题库同步 · P0

此处「同步」特指**内容同步**：上游 Git 产物 → 应用内容库的单向、版本化、幂等管道。用户数据同步见 FR-5。

**FR-3.1 触发方式**：上游 `main` 分支 `git tag` 推送触发（主）；内容维护者手动触发；兜底定时每日 03:00（Asia/Shanghai）。

**FR-3.2 管道步骤（顺序不可调整）**
1. 拉取指定 tag 的 `manifest.jsonl`、`knowledge/`、`questions/`、`admission/`。
2. 对有变更的单元执行 `python3 scripts/validate.py --unit <unit_id>`，非全绿即中止并输出报告。
3. 按 §3.2 准入规则过滤，按 §3.3 归一化。
4. 生成不可变内容包：`content_version`、实体清单、单元级开关、变更摘要（新增／更新／墓碑数量）、源文件 SHA-256 清单。
5. 发布到内容存储与 CDN，更新 `content_release` 表中的当前正式版本与预览版本。
6. 客户端启动时比对本地 `content_version`，按单元增量拉取变更部分。

**FR-3.3 幂等与变更语义**
以 `id`（`kb_id` / `q_id`）为主键执行 upsert；连续执行两次不产生重复记录、不产生重复 `content_version`。删除采用**墓碑标记**（`deleted=true` + 版本号递增），不做物理删除，保证持有旧版本客户端可平滑升级。

**FR-3.4 预览／正式双包**
`verified=true` 内容进入正式包；仅通过结构校验但 `verified=false` 的内容进入预览包，供内容维护者在受控入口查看，不对考生开放。正式包为空时，应用以 `golden` 350 道真题作为可练习内容，并展示「知识点内容准备中」状态，不显示空白页。

**验收标准**
- 对 u-034（26 题）与 golden（350 题）执行导入，条数、答案、选项文本、溯源字段与源文件逐字段比对一致。
- 同一 tag 连续执行两次，`content_version` 不变、实体总数不变。
- 500 题规模单单元同步耗时 ≤ 60 秒；同步失败不切版本，客户端继续使用上一版本。

### FR-4 刷题 · P0

**FR-4.1 题型与判题**
仅支持 `single` / `multi` / `judge`。`multi` 采用完全匹配判正确（漏选、错选均判错，不设部分分）；`judge` 选项固定为「正确／错误」。判题逻辑实现为纯函数 `judge(type, answer_keys, user_keys) -> bool` 并配套单测覆盖全部枚举组合。

**FR-4.2 练习模式**
| 模式 | 选题规则 |
| --- | --- |
| 章节练习 | 按 `level / unit_id` 选题，顺序或随机 |
| 专项练习 | 按 `type / difficulty / bloom / course.chapter / source_kb_id` 组合筛选 |
| 错题重做 | 错题本内题目，按错误次数降序 |
| 收藏练习 | 收藏题 |
| 每日任务 | 到期复习卡片 + 推荐新题，题量默认 30 |
| 模拟考试 | 见 FR-4.4 |

**FR-4.3 答题交互**
即时判题（可配置为交卷后统一判题）、解析展示（含 `explanation` 与溯源跳转）、答题卡、单题计时与总计时、暂停/续做、断点恢复、上一题/下一题、中途退出自动保存进度。

**FR-4.4 模拟考试**
组卷默认按 golden 题型分布加权（`single` 40% / `multi` 30% / `judge` 30%），题量默认 50 题、时长默认 60 分钟；计分按 §3.3 分值口径；交卷生成成绩单（总分、正确率、分题型正确率、耗时、错题清单），归入 `exam_session`。

**验收标准**
- 三种题型判题准确率 100%（以 golden 350 题为回归集）。
- 断网状态下完成 50 题，恢复联网后事件不丢不重，统计值与在线作答一致。
- 任一题目解析页可在 2 次点击内到达 `source_kb_id` 卡片及其原 PDF 页码。

### FR-5 用户与记忆／刷题情况同步 · P0

**FR-5.1 账号体系**
本期采用微信授权登录（小程序形态），服务端签发会话令牌并维护设备会话；同一账号最多 5 台设备会话。登出仅清除本地令牌，云端数据保留。游客模式下产生的进度在首次登录时按 `event_id` 合并入账号，不产生重复计数。

**FR-5.2 同步对象与分类处理**

| 类别 | 实体 | 处理策略 |
| --- | --- | --- |
| 事件类（追加） | `answer_event`、笔记变更、收藏/取消收藏、错题状态变更 | 客户端生成 UUID `event_id` 入队上报；服务端按 `(user_id, event_id)` 幂等去重；禁止客户端上传累计值覆盖 |
| 状态类（合并） | `card_review_state`（记忆情况） | 带 `version` + `updated_at`；冲突按「复习进度更靠前」合并，比较顺序：`reps` → `last_reviewed_at` → `version` → `ease` |
| 派生类（服务端计算） | `daily_stat`、正确率、连续打卡、掌握度 | 由服务端从事件流聚合，客户端只做展示与缓存，不参与冲突裁决 |

采用「事件追加 + 服务端聚合」而非「客户端快照覆盖」，原因是累计计数在多端并发写入下用 last-write-wins 会系统性丢失答题记录。

**FR-5.3 同步协议**
客户端维护上报队列与 `since_cursor`；联网即触发，前台每 30 秒增量拉取一次，应用进入后台时上报一次。游标单调递增不回退；服务端返回 `next_cursor` 与变更实体集合。

**FR-5.4 离线与失败处理**
本地队列上限 5,000 事件，超出按 `occurred_at` 淘汰最旧并给出可读提示；上报失败按指数退避重试（1s/2s/4s/8s/16s，上限 5 次），失败原因与重试次数写入本地可追溯日志。

**验收标准**
- 双端并发各答 50 题（含 10 个同题不同答案），收敛后总答题数为 100，重复 `event_id` 上报不增加计数。
- 同一卡片双端分别提交不同反馈，合并结果严格符合 §5.2 的比较顺序。
- 飞行模式下完成卡片复习与刷题，恢复网络 30 秒内两端状态一致。

### FR-6 通用刷题特性

| 编号 | 特性 | 优先级 | 要点 |
| --- | --- | --- | --- |
| FR-6.1 | 错题本 | P1 | 自动收录、按错误次数/最近错误时间排序、支持「连续答对 2 次自动移出」、手动移出与备注 |
| FR-6.2 | 收藏与笔记 | P1 | 题目收藏、卡片笔记、笔记随账号同步 |
| FR-6.3 | 学习报告 | P1 | 正确率趋势、分课程/题型/难度正确率、卡片掌握度分布、连续打卡天数、学习时长 |
| FR-6.4 | 每日计划与提醒 | P1 | 每日到期卡片数 + 推荐题量，可配置；订阅消息提醒（默认关闭，用户主动开启） |
| FR-6.5 | 全文搜索 | P1 | 题干、知识点要点、易错点、课程名的分词检索，结果按相关度排序并高亮命中词 |
| FR-6.6 | 显示与可访问性 | P1 | 深色模式、字号三档、题干与选项对比度不低于 4.5:1 |
| FR-6.7 | 题目纠错反馈 | P1 | 对题目提交「答案有误／解析有误／溯源页码有误」反馈，携带 `q_id` 与 `content_version`，回流至上游复核流程 |
| FR-6.8 | 离线内容包 | P2 | 已学单元的内容包与页图可整体缓存，支持手动清理与容量展示 |
| FR-6.9 | 学习排行／小组 | P2 | 仅限用户主动加入的小组内展示打卡与正确率排名，默认关闭 |
| FR-6.10 | 导入导出与 Anki | P2 | 按上游 README 的三端导出规划，支持导出个人错题与卡片为 Anki 牌组 |

---

## 5. 数据模型

应用侧实体（主键与关键字段；完整 DDL 在技术方案阶段产出）。

| 实体 | 主键 | 关键字段 | 说明 |
| --- | --- | --- | --- |
| `user` | `user_id` | `openid, nickname, created_at, settings_json` | 微信授权映射 |
| `device_session` | `session_id` | `user_id, device_id, token_hash, last_active_at` | 最多 5 会话 |
| `course` | `unit_id` | `level, name, source_pdf, pages, sha256, content_version` | 由 `manifest` 生成 |
| `knowledge_card` | `kb_id` | `unit_id, title, points_md, chart_md, pitfalls_md, source_pdf, source_pages, evidence, verified, revision, deleted, version` | wiki 卡片 |
| `question` | `q_id` | `unit_id, type, stem, options_json, answer_keys, explanation, difficulty, bloom, origin, score, source_kb_id, source_pdf, source_pages, course, chapter, source_gid, inferred_flags, verified, deleted, version` | 归一化后的题目 |
| `content_release` | `content_version` | `channel(formal/preview), entity_counts, source_hashes, created_at, is_current` | 内容版本登记 |
| `card_review_state` | `(user_id, kb_id)` | `ease, interval_days, due_at, reps, lapses, last_reviewed_at, version` | 记忆情况 |
| `answer_event` | `event_id` | `user_id, q_id, user_keys, is_correct, elapsed_ms, mode, session_id, occurred_at, content_version` | 答题事件流，追加不更新 |
| `mistake` | `(user_id, q_id)` | `wrong_count, last_wrong_at, consecutive_correct, removed_at, note` | 错题本 |
| `favorite` | `(user_id, target_type, target_id)` | `created_at` | 卡片/题目收藏 |
| `note` | `note_id` | `user_id, target_type, target_id, content, updated_at, version` | 笔记 |
| `exam_session` | `exam_id` | `user_id, question_ids, answers_json, score, started_at, submitted_at, duration_ms` | 模拟考成绩单 |
| `daily_stat` | `(user_id, stat_date)` | `answered, correct, reviewed_cards, study_ms` | 服务端聚合产物 |
| `sync_cursor` | `(user_id, device_id)` | `cursor, updated_at` | 增量同步游标 |
| `feedback` | `feedback_id` | `user_id, q_id, kind, content, content_version, status` | 题目纠错 |

**引用完整性约束**：`question.source_kb_id` 必须指向存在的 `knowledge_card`（真题无对应卡片时允许为空并标记）；`source_pdf + source_pages` 必须与 `course` 的 `pages` 相容。

---

## 6. 同步机制详述

### 6.1 两条独立链路

```
[上游 Git 仓库] --FR-3 内容同步(单向/版本化/幂等)--> [内容库 + CDN] --增量拉取--> [客户端]
[客户端 A/B]    --FR-5 用户数据同步(双向/事件追加)--> [用户数据服务] --增量下发--> [客户端]
```

两条链路不共用版本号、不共用存储、不共用失败重试策略；内容同步失败不影响用户数据同步，反之亦然。

### 6.2 冲突裁决矩阵

| 场景 | 裁决规则 | 依据 |
| --- | --- | --- |
| 同一 `event_id` 重复上报 | 忽略，返回已存在结果 | 幂等去重 |
| 双端同时答不同题 | 全部保留，服务端按时间排序聚合 | 事件追加语义 |
| 同一卡片双端不同反馈 | 比较 `reps` → `last_reviewed_at` → `version` → `ease`，取更靠前者 | §5.2 |
| 同一笔记双端编辑 | 取 `updated_at` 较新者，旧版本写入历史表可回溯 | 状态类 LWW |
| 客户端 `content_version` 落后 | 按单元增量拉取，不重置任何用户进度 | 版本化内容包 |
| 客户端上报的 `content_version` 与服务端当前版本不一致 | 事件照常接收并标记版本，仅在学习报告中提示「统计跨内容版本」 | 保留历史行为 |

### 6.3 状态与失败可观测性

内容同步每轮产出一份同步报告（tag、validate 结果、各单元实体数、变更摘要、耗时、失败原因）；用户数据同步在客户端保留最近 200 条同步日志（时间、方向、实体数、游标、失败码），供问题定位。

---

## 7. 非功能需求

| 类别 | 要求 |
| --- | --- |
| 性能 | 冷启动 ≤ 2s（P95）；题目/卡片加载 ≤ 300ms（P95，已缓存）；页图首屏 ≤ 1s（P95，WiFi）；到期队列计算在服务端完成，客户端不遍历全量卡片 |
| 离线 | 无网络时可继续复习已缓存卡片与已缓存题目；答题事件本地排队；恢复后 30s 内完成增量同步 |
| 安全 | 全链路 HTTPS；会话令牌服务端签发、设置有效期；内容存储与页图采用登录鉴权后的签名 URL，禁止公开读；用户数据按 `user_id` 严格隔离 |
| 隐私与合规 | 最小必要采集：仅微信 `openid` 与用户主动填写的昵称；不采集通讯录、位置、相册；提供账号数据导出与删除入口；源 PDF 属内部培训资料，不上传至第三方公开服务、不提供公开分享链接 |
| 体积 | 小程序主包 ≤ 2 MB、总包 ≤ 20 MB；题库、页图、PDF 一律远端按需加载，不进入安装包 |
| 兼容性 | 微信客户端近 2 年版本；Web 端支持主流 Chromium/Safari 近 2 年版本；字体与排版适配深色模式 |
| 可维护性 | 归一化、判题、SRS 调度、冲突裁决均为纯函数并配套单测；内容管道复用 `scripts/validate.py`，不复制校验规则；配置项集中管理且带默认值 |

---

## 8. 技术方案建议与选型对比

| 方案 | 优点 | 约束 | 结论 |
| --- | --- | --- | --- |
| A. 微信小程序原生 + 云托管后端 | 与「刷题小程序」形态一致；微信授权登录开箱即用；订阅消息支持每日提醒；分享入口自然 | 主包 2 MB / 总包 20 MB 限制；`wx.openDocument` 不支持页码定位；审核周期 | **本期采用** |
| B. Web PWA + 后端 | 无包体积限制；PDF.js 可做页码级定位；跨端部署灵活 | 授权登录需另行实现；无原生订阅消息；移动端留存路径较长 | 作为后续 Web 端扩展，复用同一后端与内容管道 |
| C. 纯静态站 + 本地存储 | 实现成本最低；与上游 README 的「静态刷题网站」导出规划一致 | 无账号体系，无法满足多端进度同步；内容更新依赖整站重发 | 排除（不满足 FR-5） |

**本期默认技术口径**（已拍板，作为实现基线）：

- 前端：微信小程序原生；业务逻辑中的纯函数（判题、SRS、冲突裁决）独立成模块，便于 B 方案复用。
- 内容管道：Python 脚本，读取上游 Git 产物，先调用 `scripts/validate.py`，再按 §3.3 归一化，产出 JSON 内容包上传对象存储；`exam-app/src/` 下按 `pipeline/`、`miniprogram/`、`server/` 分层。
- 后端：关系型数据库（PostgreSQL 或云开发数据库）承载用户数据与内容版本登记；事件表按 `user_id` 分区；内容包与页图放对象存储 + CDN，签名 URL 鉴权。
- 时区统一 `Asia/Shanghai`；内容版本、同步游标、SRS 到期判定均以此为准。

若后续改选 B 方案，需新增授权登录与消息推送替代实现，内容管道与后端可零改动复用；改选 C 方案则需移除 FR-5 全部需求，属范围变更而不只是技术变更。

---

## 9. 验收与测试要求

1. **数据一致性测试**：内容包与上游源文件逐字段比对；同一 tag 幂等执行；墓碑与增量拉取；双端并发冲突矩阵全覆盖。
2. **纯函数单测**：`normalize_options` / `normalize_answer` / `judge` / `next_review_state` / `merge_review_state` 各自覆盖正常、边界、非法输入三类用例，共不少于 40 个用例。
3. **回归集**：以 `questions/golden/golden_raw.jsonl` 350 题作为判题与解析渲染回归基准。
4. **端到端场景**：登录 → 复习卡片 → 刷题 → 溯源跳转原 PDF 页 → 换设备续做 → 模拟考 → 查看学习报告，全链路成功。
5. **上线准入清单**：`validate.py` 全绿、内容包 SHA-256 登记一致、判题单测全绿、双端同步压测通过、隐私与鉴权检查项通过、包体积达标。

---

## 10. 里程碑与交付物

| 里程碑 | 内容 | 交付物 |
| --- | --- | --- |
| M0 | 需求基线（本文档）、目录与工程骨架 | `exam-app/docs/PRD-v1.0.md`、`exam-app/src/` 骨架 |
| M1 | 内容同步管道与归一化 | 管道脚本、内容版本包、同步报告、单测 |
| M2 | MVP：卡片 + 页图查看 + 刷题 + 本地进度 | 小程序可运行版本（游客可用） |
| M3 | 账号体系与双向同步 | 用户数据服务、事件流与冲突裁决、离线队列 |
| M4 | 通用特性 P1 项 | 错题本、统计、搜索、每日计划、纠错反馈 |
| M5 | 验收与发布 | 上线准入清单、回归报告、发布版本 |

---

## 11. 风险、依赖与默认假设

| 风险 / 依赖 | 影响 | 处置（默认口径） |
| --- | --- | --- |
| 上游 `verified` 全为 `false`，正式内容包为空 | 应用无可展示卡片 | 采用 FR-3.4 预览／正式双包；正式包为空时以 golden 350 题开放练习并显示明确状态，不显示空白页 |
| 源 PDF 为内部培训资料 | 外泄合规风险 | 全部内容需登录鉴权 + 签名 URL；禁止公开读、禁止第三方公开 CDN、禁止生成公开分享链接 |
| 小程序包体积限制 | 无法内置题库与页图 | 内容与素材全部远端按需加载，见 §7 体积项 |
| golden 与生成题字段结构不一致 | 导入失败或判题错误 | §3.3 归一化层 + 单测，禁止客户端推断 |
| 全量页图约 277 MB | 存储与生成成本 | 按 `keep` 页优先生成（约 1,000 页 / 57 MB），其余按需补生成，按单元懒加载 |
| `wx.openDocument` 无法页码定位 | 溯源体验下降 | 主通道采用页图，PDF 打开仅作全文查阅辅助 |
| 上游数据契约已冻结 v1.0 | 应用不得反向要求上游改字段 | 所有适配在应用侧归一化层完成 |

---

## 附录 A：上游字段 → 应用字段映射速查

| 应用字段 | 上游来源 |
| --- | --- |
| `course.unit_id / level / name / source_pdf / pages / sha256` | `manifest.unit_id / level / path / path / pages / sha256`（`name` 取文件名去序号与扩展名） |
| `knowledge_card.*` | `knowledge/<等级>/<unit>.md` 的 `## kb-...` 条目 + 正文分段 |
| `question.*`（生成题） | `questions/<等级>/<unit>.jsonl` 同行字段 |
| `question.*`（真题） | `questions/golden/golden_raw.jsonl` 的 `golden_id → q_id`，`options`/`answer` 经 §3.3 归一化 |
| `content_release.source_hashes` | 本次同步涉及的上游文件 SHA-256 清单 |
| 页图 URL 规则 | `work/<unit>/pages/p<三位页号>.jpg` → 对象存储路径 `pages/<unit_id>/<page>.jpg` |

## 附录 B：`exam-app/` 目录约定

```
exam-app/
├── README.md                 # 目录用途、与主仓库关系、开发入口
├── docs/
│   └── PRD-v1.0.md           # 本文档（需求基线）
└── src/                      # 后续代码统一落位
    ├── pipeline/             # 内容同步管道与归一化（Python）
    ├── server/               # 用户数据服务、事件流、冲突裁决
    ├── miniprogram/          # 微信小程序前端
    └── tests/                # 纯函数单测、数据一致性测试、回归集
```

本目录与主仓库的 `knowledge/`、`questions/`、`pdfs/`、`scripts/` 保持只读消费关系：应用代码不修改上游产物，上游产物变更通过 FR-3 内容同步管道单向流入。
