# 认证考试知识点记忆与刷题应用 · 产品需求文档（PRD v1.1）

| 项目 | 内容 |
| --- | --- |
| 文档版本 | v1.1（需求基线·修订版，取代 v1.0） |
| 日期 | 2026-12-14 |
| 上游仓库 | `中级认证考试知识点` |
| 落地目录 | `exam-app/`（本文档位于 `exam-app/docs/`，代码位于 `exam-app/src/`） |
| 部署条件 | 用户自有 Web 服务器与域名，全站 HTTPS |
| 规范依据 | `.workbuddy/skills/exam-kb/references/data-contract.md` v1.0（已冻结） |
| 文档状态 | 需求基线已确立，可直接进入技术方案设计与实现 |

### 修订记录（相对 v1.0）

| 编号 | 变更 | 影响范围 |
| --- | --- | --- |
| C-1 | 前端形态由微信小程序原生改为 **Web 端（响应式 + PWA）**，部署在自有服务器与域名 | §2、§7、§9、§10、§12、附录 B |
| C-2 | 新增前端弹性布局与移动端适配的完整约束（移动优先、断点、触控、安全区） | 新增 §7 |
| C-3 | 原 PDF 查看由「页图主通道」改为 **PDF.js 直接渲染原 PDF，页码级直达并支持前后全文浏览**；页图降级为弱网缓存 | §3.1、FR-2、§8、§12、附录 A |
| C-4 | 明确 **wiki 卡片、刷题后解析、背题模式** 三处统一溯源入口；新增背题模式定义 | FR-1.4、FR-2.2、FR-4.5 |
| C-5 | 账号体系改为自有 Web 账号（邮箱/手机号 + 密码），不依赖微信开放平台 | FR-5.1、§5、§12 |

---

## 1. 背景、目标与范围

### 1.1 上游资产盘点（实测口径，2026-12-14）

本应用是上游「知识点抽取与题库生产仓库」的消费端。上游资产的实际规模与字段形态构成全部需求约束的事实基础：

| 资产 | 路径 | 规模 | 关键字段 | 应用侧用途 |
| --- | --- | --- | --- | --- |
| 身份清单 | `manifest.jsonl` | 106 行：64 `extract` / 7 `golden_set` / 35 `duplicate_skip` | `path, level, role, sha256, pages, bytes, unit_id` | 课程树、PDF 元信息、内容版本校验 |
| 源课件 | `pdfs/{初级,中级,高级}/` | 抽取单元 4,856 页、446.3 MB；全部 PDF 689.7 MB | 文件本身 | 原 PDF 查看（PDF.js 直接渲染） |
| 页级判定 | `admission/<unit_id>.jsonl`、`page_inventory.jsonl` | 页清单 4,856 行；u-034 判定 91 行（`keep` 18 / `reject` 73） | `unit_id, page, page_class, disposition, reason` | 溯源范围、预渲染预热优先级 |
| 知识点 | `knowledge/<等级>/<unit_id>.md` | 条目编号 `kb-<unit>-<三位序号>`；现完成 u-034 | `unit_id, level, course, source_pdf, source_pages, disposition, examability, page_class, evidence, verified, revision`，正文含要点／图表转述／易错点 | wiki 卡片内容源 |
| 生成题库 | `questions/<等级>/<unit_id>.jsonl` | u-034 共 26 题（`single` 13 / `multi` 6 / `judge` 7） | `id, type, stem, options(数组), answer, explanation, difficulty, bloom, origin, source_kb_id, source_ref{pdf,pages}, verified, version` | 刷题内容源 |
| 真题基准集 | `questions/golden/golden_raw.jsonl` | 350 题（`single` 140 / `multi` 105 / `judge` 105） | `golden_id, no, type, score, stem, options(对象), answer, explanation, course{course,chapter}, source_gid, source_pdf, problems, stem_key` | 模拟考、出题风格校准、题库内容源 |
| 页图 | `work/<unit>/pages/*.jpg` | u-034 为 91 页／5.03 MB，平均 57 KB/页 | 文件本身 | 弱网／低端机降级缓存，非主通道 |
| 校验工具 | `scripts/validate.py` | 硬校验：编号、枚举、溯源、引用完整性、SimHash 去重 | — | 内容同步管道的准入门 |

**关键进度事实**：截至本文档日期，知识点与题目产物仅完成 u-034 一个单元，且 `verified` 全部为 `false`。依据数据契约 §4，`verified=false` 的条目不得进入最终题库导出。因此内容同步管道必须同时具备「准入过滤」与「预览／正式双包」能力，否则会出现上线空库或上线未复核内容两种偏差。

### 1.2 产品目标

把仓库中「可溯源的知识点 + 客观题库」转化为面向个人的 **记忆 → 练习 → 回溯原文 → 进度云同步** 闭环。四项可量化目标：

1. **内容可达**：任一已复核知识点、任一题目解析、任一背题条目，1 次点击直达原 PDF 的对应页，并可连续浏览该页前后全部内容；任一题目 2 次点击内可回溯至其 `source_kb_id` 卡片。
2. **记忆有效**：知识点卡片按间隔重复调度，日到期复习量可配置（默认 20 张/日），到期队列不堆积超过 2 日。
3. **数据一致**：同一账号多端的记忆状态与答题记录在 30 秒内收敛，计数类指标无重复、无丢失。
4. **移动端可用**：375 px 宽度下全部核心路径（卡片复习、刷题、解析溯源、PDF 阅读）无横向滚动、无遮挡，可点元素触控尺寸达标。

### 1.3 本期范围边界

**本期交付**：Web 响应式前端与 PWA、wiki 卡片与间隔重复记忆、原 PDF 页码级查看与全文浏览、背题模式、题库内容同步管道、三种题型刷题与模拟考、账号体系与进度云同步、通用刷题特性（错题本、收藏、统计、搜索、每日计划等）。

**本期不做**：内容生产与人工复核后台（复用上游 `spotcheck/` 与 PR 流程）；社区／UGC 出题；支付与会员体系；直播课与视频内容；跨考试品类扩展（仅支持初级／中级／高级三个 `level`）；小程序原生端。

---

## 2. 用户、角色与场景

| 角色 | 定义 | 主要权限 |
| --- | --- | --- |
| 考生（主角色） | 备考人员，使用桌面或移动浏览器访问自有域名 | 卡片记忆、刷题与背题、查看 PDF 全文、维护个人进度与笔记 |
| 内容维护者 | 上游仓库维护者，非终端用户角色 | 触发内容同步、切换预览／正式包、查看同步报告 |
| 游客 | 未登录访问者 | 只读浏览课程树与样例卡片、样例题，不可写进度 |

**核心用户旅程**：浏览器登录 → 选择等级与课程 → 按到期队列复习卡片 / 按章节刷题或背题 → 答错自动进入错题本 → 点击卡片溯源徽标或解析中的「查看原 PDF 第 N 页」直达对应页并前后翻阅原文核对 → 返回原页面继续 → 换设备打开同一域名，进度与错题自动同步 → 查看学习报告与次日计划。

---

## 3. 术语与数据契约

### 3.1 术语表

| 术语 | 定义 |
| --- | --- |
| 单元（unit） | `manifest.jsonl` 中一个 `extract` 角色 PDF，编号 `u-001..u-064`，等价于应用侧一门课程 |
| 知识点（kb / 卡片） | 一个 `kb-<unit>-NNN` 条目，应用侧渲染为一张 wiki 卡片 |
| 题目（question） | 一个 `q-<unit>-NNN` 或 `q-golden-NNN` 条目，题型仅 `single` / `multi` / `judge` |
| 内容版本（content_version） | 一次内容同步产出的不可变内容包标识，取包内所有实体规范化序列化后的 SHA-256 前 16 位 |
| 记忆情况 | 用户对每张卡片的间隔重复状态（`card_review_state`） |
| 刷题情况 | 用户产生的答题事件流、背题进度及其派生物（错题、收藏、统计、考试成绩） |
| 背题模式 | 不做作答，直接展示题干 + 答案 + 解析 + 溯源入口的记题模式 |
| 页码深链 | `/pdf/<unit_id>?page=<n>&from=<来源>`，打开 PDF 阅读器并直接定位到第 n 页 |
| 溯源入口 | 复用同一组件渲染的「查看原 PDF 第 N 页」链接，出现在卡片、解析、背题三处 |
| 弹性布局 | 移动优先的 Flexbox / CSS Grid + 相对单位布局，随视口宽度重排而非固定像素宽度 |
| 页图缓存 | 由 PDF 逐页预渲染的 JPG，仅作弱网／低端机降级，不承担溯源定位职责 |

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
卡片渲染上游知识点条目的全部语义：标题、`level`／`course` 归属、要点、图表转述（Markdown 表格或 Mermaid）、易错点，以及常驻的**溯源徽标**（课程名 + `source_pdf` 文件名 + `source_pages` + `evidence` 摘要）。溯源徽标为可点击元素，使用统一溯源入口组件跳转 FR-2 的页码深链；`source_pages` 为多页时逐个渲染可点页码。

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

**FR-1.4 双向关联与溯源入口**
卡片详情展示由 `source_kb_id` 反查的关联题目列表（可一键进入专项练习或背题模式）；题目解析与背题详情展示 `source_kb_id` 卡片入口。卡片、解析、背题三处的原 PDF 入口统一由 `SourceLink` 组件渲染，链接文本固定为「查看原 PDF 第 N 页」，点击后按 FR-2 直达目标页。

**FR-1.5 个人标注**
卡片支持收藏与自由文本笔记，笔记随 FR-5 同步。

**验收标准**
- u-034 的知识点条目可完整渲染，图表转述表格不丢失行；溯源徽标显示的页码与 `source_pages` 逐项一致，多页时逐页可点。
- 对同一卡片连续提交「记得」反馈，按上表间隔公式计算的 `due_at` 与纯函数单测结果一致，误差 0 天。
- 到期队列在同一账号双端拉取结果完全一致。

### FR-2 原 PDF 查看 · P0

**FR-2.1 主通道 = 浏览器内直接渲染原 PDF（本期采用）**
采用 `pdfjs-dist`（PDF.js）在 Web 端渲染**原始 PDF 文件**，而非页图拼装。阅读器以 `unit_id` 定位到 `course.source_pdf` 对应的 PDF，通过服务端 HTTP Range（`Accept-Ranges: bytes`）按段取数，避免一次性下载整份文件（原 PDF 平均约 7.0 MB，单份最大可超 13 MB）。

- **页码级直达**：打开时优先渲染 `page` 参数指定的目标页并滚动至视口顶部，目标页高亮；随后预取前后各 2 页。
- **前后全部内容可浏览**：连续滚动模式，支持上一页／下一页、页码输入跳转、缩略图导航、目录（PDF 书签）跳转、缩放与「适配宽度」、页内文本查找；目标页之前与之后的所有页均可正常阅读，无范围限制。
- **移动端阅读**：阅读器在窄屏下全屏呈现，工具栏折叠为底部操作条，支持滑动翻页与双指缩放，页码输入与目录以抽屉形式呈现。
- **降级通道**：弱网或低端设备渲染失败时，可切换至 `work/<unit>/pages/*.jpg` 页图缓存浏览同样的前后内容；页图缺失时给出明确提示并提供「打开完整 PDF」下载入口。

**FR-2.2 页码深链与三处入口**
统一深链 `/pdf/<unit_id>?page=<n>&from=<kb_id|q_id|recite>`；同时兼容 `#page=<n>` 以便浏览器原生 PDF 查看器也能定位。

| 入口 | 来源 | 目标页码取值 |
| --- | --- | --- |
| wiki 卡片溯源徽标 | `from=kb_id` | `knowledge_card.source_pages[n]` |
| 刷题后解析 | `from=q_id` | `question.source_pages[0]`；无则经 `source_kb_id` 取其 `source_pages[0]` |
| 背题模式 | `from=recite` | 同上题目溯源规则 |
| 错题本详情 | `from=q_id` | 同上题目溯源规则 |

深链必须校验 `1 <= page <= manifest.pages`，越界给出明确提示并回退到首页。阅读器提供「返回卡片／返回题目」按钮，且浏览器返回键可回到来源页原滚动位置。

**FR-2.3 加载与鉴权口径**
- 服务端需开启并透传 HTTP Range；PDF 静态资源走同源鉴权代理或短时效签名 URL，登录后才可取流，禁止公开读。
- 目标页首屏渲染 ≤ 1.5 秒（P95，WiFi）；连续滚动时仅保留视口附近 ±3 页的渲染层，其余页释放以控制移动端内存。
- 页图缓存为可选产物：全量约 277 MB，按 `keep` 页优先生成约 1,000 页 / 57 MB，按单元懒加载，不随前端构建产物分发。

**验收标准**
- 从卡片、解析、背题三处入口点击后，均直接显示对应 PDF 的目标页，页码显示值与深链 `page` 一致。
- 从目标页向前、向后连续翻阅至该 PDF 首页与末页均可正常渲染，无空白页、无页码跳变。
- 深链页码越界、PDF 取流失败、页图降级三种情形均有独立可读提示与重试入口。

### FR-3 题库同步 · P0

此处「同步」特指**内容同步**：上游 Git 产物 → 应用内容库的单向、版本化、幂等管道。用户数据同步见 FR-5。

**FR-3.1 触发方式**：上游 `main` 分支 `git tag` 推送触发（主）；内容维护者手动触发；兜底定时每日 03:00（Asia/Shanghai）。

**FR-3.2 管道步骤（顺序不可调整）**
1. 拉取指定 tag 的 `manifest.jsonl`、`knowledge/`、`questions/`、`admission/`；同步 `pdfs/` 中对应原 PDF 的部署副本。
2. 对有变更的单元执行 `python3 scripts/validate.py --unit <unit_id>`，非全绿即中止并输出报告。
3. 按 §3.2 准入规则过滤，按 §3.3 归一化。
4. 生成不可变内容包：`content_version`、实体清单、单元级开关、变更摘要（新增／更新／墓碑数量）、源文件 SHA-256 清单（含 PDF 的 SHA-256）。
5. 发布到服务器内容目录与静态资源路径，更新 `content_release` 表中的当前正式版本与预览版本。
6. 前端启动时比对本地 `content_version`，按单元增量拉取变更部分。

**FR-3.3 幂等与变更语义**
以 `id`（`kb_id` / `q_id`）为主键执行 upsert；连续执行两次不产生重复记录、不产生重复 `content_version`。删除采用**墓碑标记**（`deleted=true` + 版本号递增），不做物理删除，保证持有旧版本客户端可平滑升级。

**FR-3.4 预览／正式双包**
`verified=true` 内容进入正式包；仅通过结构校验但 `verified=false` 的内容进入预览包，供内容维护者在受控入口查看，不对考生开放。正式包为空时，应用以 `golden` 350 道真题作为可练习内容，并展示「知识点内容准备中」状态，不显示空白页。

**验收标准**
- 对 u-034（26 题）与 golden（350 题）执行导入，条数、答案、选项文本、溯源字段与源文件逐字段比对一致。
- 同一 tag 连续执行两次，`content_version` 不变、实体总数不变。
- 500 题规模单单元同步耗时 ≤ 60 秒；同步失败不切版本，客户端继续使用上一版本。

### FR-4 刷题与背题 · P0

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
| 背题模式 | 见 FR-4.5，不做作答 |
| 模拟考试 | 见 FR-4.4 |

**FR-4.3 答题交互**
即时判题（可配置为交卷后统一判题）、解析展示（含 `explanation`、卡片入口与统一溯源入口组件）、答题卡、单题计时与总计时、暂停/续做、断点恢复、上一题/下一题、中途退出自动保存进度。

**FR-4.4 模拟考试**
组卷默认按 golden 题型分布加权（`single` 40% / `multi` 30% / `judge` 30%），题量默认 50 题、时长默认 60 分钟；计分按 §3.3 分值口径；交卷生成成绩单（总分、正确率、分题型正确率、耗时、错题清单），归入 `exam_session`。

**FR-4.5 背题模式（记题模式）**
与做题模式并列的一级入口，用于快速记忆题目：默认直接展示**题干 + 全部选项 + 正确答案 + 解析 + 溯源入口**，支持「先隐藏答案再自测」的切换、上一题/下一题、进度指示、标记「已记住」、加入收藏。

- 选题范围与 FR-4.2 的章节／专项／错题／收藏筛选共用同一套筛选器。
- 每道题必须提供「查看原 PDF 第 N 页」链接，口径与 FR-2.2 的 `from=recite` 一致。
- 浏览进度与「已记住」标记写入 `recite_progress`，随 FR-5 同步；背题模式不产生 `answer_event`，不计入正确率统计。

**验收标准**
- 三种题型判题准确率 100%（以 golden 350 题为回归集）。
- 断网状态下完成 50 题，恢复联网后事件不丢不重，统计值与在线作答一致。
- 任一题目解析页与背题页可在 2 次点击内到达 `source_kb_id` 卡片及其原 PDF 目标页。
- 背题模式 100 题连续翻阅无答案错配，进度与标记在双端一致。

### FR-5 用户与记忆／刷题情况同步 · P0

**FR-5.1 账号体系**
本期采用自有 Web 账号：邮箱或手机号 + 密码注册登录，服务端签发 HttpOnly 会话 Cookie（或短时效 JWT）并维护设备会话；同一账号最多 5 台设备会话。密码以带盐哈希存储，支持找回密码。登出仅清除本地会话，云端数据保留。游客模式下产生的进度在首次登录时按 `event_id` 合并入账号，不产生重复计数。微信扫码登录需开放平台资质，本期不引入；后续接入只需新增一种 `auth_provider`，用户数据结构不变。

**FR-5.2 同步对象与分类处理**

| 类别 | 实体 | 处理策略 |
| --- | --- | --- |
| 事件类（追加） | `answer_event`、笔记变更、收藏/取消收藏、错题状态变更 | 客户端生成 UUID `event_id` 入队上报；服务端按 `(user_id, event_id)` 幂等去重；禁止客户端上传累计值覆盖 |
| 状态类（合并） | `card_review_state`（记忆情况）、`recite_progress`（背题进度） | 带 `version` + `updated_at`；记忆状态冲突按「复习进度更靠前」合并，比较顺序：`reps` → `last_reviewed_at` → `version` → `ease`；背题进度取 `view_count` 较大者，相同则取 `updated_at` 较新者 |
| 派生类（服务端计算） | `daily_stat`、正确率、连续打卡、掌握度 | 由服务端从事件流聚合，客户端只做展示与缓存，不参与冲突裁决 |

采用「事件追加 + 服务端聚合」而非「客户端快照覆盖」，原因是累计计数在多端并发写入下用 last-write-wins 会系统性丢失答题记录。

**FR-5.3 同步协议**
客户端维护上报队列与 `since_cursor`；联网即触发，前台每 30 秒增量拉取一次，页面进入后台（`visibilitychange`）时上报一次。游标单调递增不回退；服务端返回 `next_cursor` 与变更实体集合。

**FR-5.4 离线与失败处理**
本地队列上限 5,000 事件，超出按 `occurred_at` 淘汰最旧并给出可读提示；上报失败按指数退避重试（1s/2s/4s/8s/16s，上限 5 次），失败原因与重试次数写入本地可追溯日志。PWA Service Worker 缓存已加载的内容包与最近阅读的 PDF 分段。

**验收标准**
- 双端并发各答 50 题（含 10 个同题不同答案），收敛后总答题数为 100，重复 `event_id` 上报不增加计数。
- 同一卡片双端分别提交不同反馈，合并结果严格符合 FR-5.2 的比较顺序。
- 飞行模式下完成卡片复习、刷题与背题，恢复网络 30 秒内两端状态一致。

### FR-6 通用刷题特性

| 编号 | 特性 | 优先级 | 要点 |
| --- | --- | --- | --- |
| FR-6.1 | 错题本 | P1 | 自动收录、按错误次数/最近错误时间排序、支持「连续答对 2 次自动移出」、手动移出与备注 |
| FR-6.2 | 收藏与笔记 | P1 | 题目收藏、卡片笔记、笔记随账号同步 |
| FR-6.3 | 学习报告 | P1 | 正确率趋势、分课程/题型/难度正确率、卡片掌握度分布、连续打卡天数、学习时长 |
| FR-6.4 | 每日计划与提醒 | P1 | 每日到期卡片数 + 推荐题量，可配置；浏览器通知（Web Push）或邮件提醒，默认关闭、用户主动开启 |
| FR-6.5 | 全文搜索 | P1 | 题干、知识点要点、易错点、课程名的分词检索，结果按相关度排序并高亮命中词 |
| FR-6.6 | 显示与可访问性 | P1 | 深色模式（`prefers-color-scheme`）、字号三档、题干与选项对比度不低于 4.5:1 |
| FR-6.7 | 题目纠错反馈 | P1 | 对题目提交「答案有误／解析有误／溯源页码有误」反馈，携带 `q_id` 与 `content_version`，回流至上游复核流程 |
| FR-6.8 | 离线内容包 | P2 | 已学单元的内容包、页图缓存与已读 PDF 分段可整体缓存，支持手动清理与容量展示 |
| FR-6.9 | 学习排行／小组 | P2 | 仅限用户主动加入的小组内展示打卡与正确率排名，默认关闭 |
| FR-6.10 | 导入导出与 Anki | P2 | 按上游 README 的三端导出规划，支持导出个人错题与卡片为 Anki 牌组 |

---

## 5. 数据模型

应用侧实体（主键与关键字段；完整 DDL 在技术方案阶段产出）。

| 实体 | 主键 | 关键字段 | 说明 |
| --- | --- | --- | --- |
| `user` | `user_id` | `auth_provider, email, phone, password_hash, nickname, created_at, settings_json` | 自有 Web 账号 |
| `device_session` | `session_id` | `user_id, device_id, user_agent, token_hash, last_active_at` | 最多 5 会话 |
| `course` | `unit_id` | `level, name, source_pdf, pdf_url, pages, sha256, content_version` | 由 `manifest` 生成，`pdf_url` 指向鉴权后的 PDF 取流地址 |
| `knowledge_card` | `kb_id` | `unit_id, title, points_md, chart_md, pitfalls_md, source_pdf, source_pages, evidence, verified, revision, deleted, version` | wiki 卡片 |
| `question` | `q_id` | `unit_id, type, stem, options_json, answer_keys, explanation, difficulty, bloom, origin, score, source_kb_id, source_pdf, source_pages, course, chapter, source_gid, inferred_flags, verified, deleted, version` | 归一化后的题目 |
| `content_release` | `content_version` | `channel(formal/preview), entity_counts, source_hashes, created_at, is_current` | 内容版本登记 |
| `card_review_state` | `(user_id, kb_id)` | `ease, interval_days, due_at, reps, lapses, last_reviewed_at, version` | 记忆情况 |
| `answer_event` | `event_id` | `user_id, q_id, user_keys, is_correct, elapsed_ms, mode(practice/exam/mistake/daily), session_id, occurred_at, content_version` | 答题事件流，追加不更新；背题模式不写入 |
| `recite_progress` | `(user_id, q_id)` | `view_count, marked_memorized, last_viewed_at, updated_at, version` | 背题进度，随账号同步 |
| `mistake` | `(user_id, q_id)` | `wrong_count, last_wrong_at, consecutive_correct, removed_at, note` | 错题本 |
| `favorite` | `(user_id, target_type, target_id)` | `created_at` | 卡片/题目收藏 |
| `note` | `note_id` | `user_id, target_type, target_id, content, updated_at, version` | 笔记 |
| `exam_session` | `exam_id` | `user_id, question_ids, answers_json, score, started_at, submitted_at, duration_ms` | 模拟考成绩单 |
| `daily_stat` | `(user_id, stat_date)` | `answered, correct, reviewed_cards, recited, study_ms` | 服务端聚合产物 |
| `sync_cursor` | `(user_id, device_id)` | `cursor, updated_at` | 增量同步游标 |
| `feedback` | `feedback_id` | `user_id, q_id, kind, content, content_version, status` | 题目纠错 |

**引用完整性约束**：`question.source_kb_id` 必须指向存在的 `knowledge_card`（真题无对应卡片时允许为空并标记）；`source_pdf + source_pages` 必须与 `course` 的 `pages` 相容；`course.pdf_url` 对应的文件 SHA-256 必须与 `manifest.sha256` 一致。

---

## 6. 同步机制详述

### 6.1 两条独立链路

```
[上游 Git 仓库] --FR-3 内容同步(单向/版本化/幂等)--> [服务器内容目录 + PDF 资源] --增量拉取--> [Web 前端]
[浏览器 A/B]    --FR-5 用户数据同步(双向/事件追加)--> [用户数据服务] --增量下发--> [Web 前端]
```

两条链路不共用版本号、不共用存储、不共用失败重试策略；内容同步失败不影响用户数据同步，反之亦然。

### 6.2 冲突裁决矩阵

| 场景 | 裁决规则 | 依据 |
| --- | --- | --- |
| 同一 `event_id` 重复上报 | 忽略，返回已存在结果 | 幂等去重 |
| 双端同时答不同题 | 全部保留，服务端按时间排序聚合 | 事件追加语义 |
| 同一卡片双端不同反馈 | 比较 `reps` → `last_reviewed_at` → `version` → `ease`，取更靠前者 | FR-5.2 |
| 同一题背题进度双端不同 | 取 `view_count` 较大者，相同取 `updated_at` 较新者 | FR-5.2 |
| 同一笔记双端编辑 | 取 `updated_at` 较新者，旧版本写入历史表可回溯 | 状态类 LWW |
| 客户端 `content_version` 落后 | 按单元增量拉取，不重置任何用户进度 | 版本化内容包 |
| 客户端上报的 `content_version` 与服务端当前版本不一致 | 事件照常接收并标记版本，仅在学习报告中提示「统计跨内容版本」 | 保留历史行为 |

### 6.3 状态与失败可观测性

内容同步每轮产出一份同步报告（tag、validate 结果、各单元实体数、PDF 部署与 SHA-256 校验结果、变更摘要、耗时、失败原因）；用户数据同步在客户端保留最近 200 条同步日志（时间、方向、实体数、游标、失败码），供问题定位。

---

## 7. 前端弹性布局与移动端适配 · P0

本节为 C-2 引入的强制约束，前端所有页面（卡片、刷题、背题、解析、PDF 阅读器、统计）统一遵守。

### 7.1 布局原则

- **移动优先**：先实现 ≤600 px 单列布局，再逐级增强；采用 Flexbox 与 CSS Grid 做重排，使用 `fr`、`minmax()`、`clamp()`、`%`、`rem`、`vw/vh` 等相对单位，禁止为内容容器设置固定像素宽度。
- **流式断点**：`≤600 px`（手机）、`601–1024 px`（平板）、`>1024 px`（桌面）三档；断点处改变的是栏数与导航形态，不改变功能集合。
- **容器查询**：卡片列表、题目选项、答题卡等组件按自身容器宽度响应，避免仅依赖视口断点导致内嵌面板布局失配。

### 7.2 各视图的响应式形态

| 视图 | 手机（≤600 px） | 平板／桌面 |
| --- | --- | --- |
| 课程树 / 卡片列表 | 单列纵向，导航收为抽屉 | 左侧树 + 右侧内容双栏 |
| 卡片详情 | 单列，翻转区全宽，反馈按钮底部固定条 | 居中卡片 + 侧栏关联题目 |
| 刷题 / 背题 | 题干与选项单列，答题卡为底部弹层，解析在答案下方展开 | 左题目 + 右答题卡/解析双栏 |
| 原 PDF 阅读器 | 全屏，工具栏折叠为底栏，缩略图与目录为抽屉，适配宽度 + 双指缩放 | 左侧缩略图 + 右侧文档，工具栏常显 |
| 学习报告 | 图表单列纵向堆叠 | 多列网格 |

### 7.3 交互与可访问性约束

- 可点元素触控目标不小于 44×44 px；选项、反馈按钮、溯源入口、页码跳转按钮之间保留足够间距。
- `viewport` 声明含 `viewport-fit=cover`，底部固定条使用 `env(safe-area-inset-bottom)` 避让系统手势区。
- 全局禁止横向滚动（构建期以 375 / 768 / 1440 px 三档做溢出检查）；长题干、长 URL、代码块使用换行或局部横向滚动，不撑破页面。
- 字号三档由根 `rem` 基准驱动；深色模式跟随 `prefers-color-scheme` 并可手动覆盖。
- 表单输入在移动端聚焦时不触发自动缩放（字号 ≥16 px），虚拟键盘弹出时当前操作按钮保持可见。
- PWA：`manifest.webmanifest` + Service Worker，支持添加到主屏幕、离线打开已缓存页面。

### 7.4 验收标准

- 375 / 768 / 1440 px 三档下，核心路径（卡片复习 → 刷题或背题 → 解析溯源 → PDF 阅读 → 返回）全程无横向滚动、无元素遮挡、无功能缺失。
- 全部可点元素在 375 px 档下实测触控尺寸 ≥44×44 px。
- 移动端 PDF 阅读器可从目标页连续翻至首页与末页，缩放与页码跳转可用。
- 首屏关键资源（HTML + CSS + 主 JS）gzip 后 ≤ 200 KB，PDF.js 与内容包按需懒加载。

---

## 8. 非功能需求

| 类别 | 要求 |
| --- | --- |
| 性能 | 首屏可交互 ≤ 2s（P95）；题目/卡片加载 ≤ 300ms（P95，已缓存）；PDF 目标页首屏渲染 ≤ 1.5s（P95，WiFi）；到期队列计算在服务端完成，前端不遍历全量卡片 |
| 部署 | 自有域名全站 HTTPS；Nginx（或等价）反代前端与 API，静态 PDF 路径必须支持并透传 HTTP Range；PDF 资源经鉴权后取流 |
| 离线 | 无网络时可继续复习已缓存卡片、已缓存题目与已读 PDF 分段；答题事件与背题进度本地排队；恢复后 30s 内完成增量同步 |
| 安全 | 全链路 HTTPS；会话令牌 HttpOnly、设置有效期；密码带盐哈希；PDF 与内容包采用登录鉴权后的同源代理或短时效签名 URL，禁止公开读；用户数据按 `user_id` 严格隔离 |
| 隐私与合规 | 最小必要采集：邮箱/手机号与用户主动填写的昵称；不采集通讯录、位置、相册；提供账号数据导出与删除入口；源 PDF 属内部培训资料，禁上传至第三方公开服务、禁生成公开分享链接 |
| 体积 | 首屏关键资源 gzip ≤ 200 KB；题库、页图缓存、PDF 一律远端按需加载，不进入构建产物 |
| 兼容性 | 近 2 年主流 Chromium / Safari / Firefox，含 iOS Safari 与 Android Chrome；字体与排版适配深色模式 |
| 可维护性 | 归一化、判题、SRS 调度、冲突裁决、页码解析均为纯函数并配套单测；内容管道复用 `scripts/validate.py`，不复制校验规则；配置项集中管理且带默认值 |

---

## 9. 技术方案与选型对比

| 方案 | 优点 | 约束 | 结论 |
| --- | --- | --- | --- |
| A. Web 响应式 + PWA + 自有服务器 | 无包体积限制；PDF.js 支持页码级定位与全文浏览；桌面/移动同一套代码；自有域名与服务器可直接部署；不依赖应用商店审核 | 授权登录需自行实现；提醒需 Web Push 或邮件；依赖服务器配置 HTTP Range | **本期采用** |
| B. 微信小程序原生 + 云托管后端（v1.0 原方案） | 微信授权开箱即用；订阅消息提醒方便 | `wx.openDocument` 不支持页码定位；包体积限制；需单独维护一套前端 | 不采用；其纯函数模块与后端接口可被 A 方案复用 |
| C. 纯静态站 + 本地存储 | 实现成本最低；与上游 README 的「静态刷题网站」导出规划一致 | 无账号体系，无法满足多端进度同步；内容更新依赖整站重发 | 排除（不满足 FR-5） |

**本期默认技术口径**（已拍板，作为实现基线）：

- **前端**：Vue 3 + Vite + TypeScript，响应式布局按 §7；PDF 阅读用 `pdfjs-dist`，封装为 `PdfViewer` 组件，暴露 `unitId / page / from` 三个入参；`SourceLink` 为全站唯一溯源入口组件。采用 Vue 的理由是单文件组件与移动优先样式组织成本较低；若改用 React，纯函数层与后端接口不变，仅视图层重写。
- **后端**：Python FastAPI + PostgreSQL，与上游 `scripts/` 的 Python 工具链同语言，内容同步管道可直接调用 `validate.py`；事件表按 `user_id` 分区。
- **部署**：Nginx 反代前端静态资源与 `/api`，PDF 置于受保护目录并由后端鉴权后以 206 分段响应返回；域名启用 HTTPS；内容包与页图缓存由内容管道发布到服务器静态目录。
- **目录**：`exam-app/src/` 下按 `pipeline/`、`server/`、`web/`、`tests/` 分层。
- 时区统一 `Asia/Shanghai`；内容版本、同步游标、SRS 到期判定均以此为准。

若后续新增小程序端，需另建视图层并解决 PDF 页码定位能力的等价实现；后端、内容管道与纯函数层零改动复用。若改选 C 方案则需移除 FR-5 全部需求，属范围变更而不只是技术变更。

---

## 10. 验收与测试要求

1. **数据一致性测试**：内容包与上游源文件逐字段比对；同一 tag 幂等执行；墓碑与增量拉取；双端并发冲突矩阵全覆盖。
2. **纯函数单测**：`normalize_options` / `normalize_answer` / `judge` / `next_review_state` / `merge_review_state` / `resolve_source_page` 各自覆盖正常、边界、非法输入三类用例，共不少于 40 个用例。
3. **回归集**：以 `questions/golden/golden_raw.jsonl` 350 题作为判题与解析渲染回归基准。
4. **溯源链路测试**：卡片、解析、背题三处入口的深链页码解析、越界回退、返回来源页位置恢复、目标页前后连续翻阅到首页与末页。
5. **响应式测试**：375 / 768 / 1440 px 三档的溢出、触控尺寸、PDF 阅读器交互检查，纳入上线准入。
6. **端到端场景**：登录 → 复习卡片 → 刷题或背题 → 溯源跳转原 PDF 页并前后翻阅 → 返回 → 换设备续做 → 模拟考 → 查看学习报告，全链路成功。
7. **上线准入清单**：`validate.py` 全绿、内容包与 PDF 的 SHA-256 登记一致、判题单测全绿、双端同步压测通过、溯源与响应式测试通过、隐私与鉴权检查项通过、HTTP Range 取流验证通过。

---

## 11. 里程碑与交付物

| 里程碑 | 内容 | 交付物 |
| --- | --- | --- |
| M0 | 需求基线（v1.0 → v1.1 修订）、目录与工程骨架 | `exam-app/docs/PRD-v1.1.md`、`exam-app/src/` 骨架 |
| M1 | 内容同步管道、归一化与原 PDF 部署 | 管道脚本、内容版本包、PDF 鉴权取流、同步报告、单测 |
| M2 | MVP：响应式 Web 前端 + 卡片 + PDF 页码级查看 + 刷题与背题 + 本地进度 | 可在桌面与移动浏览器运行的版本（游客可用） |
| M3 | 账号体系与双向同步 | 用户数据服务、事件流与冲突裁决、离线队列、PWA |
| M4 | 通用特性 P1 项 | 错题本、统计、搜索、每日计划、纠错反馈 |
| M5 | 验收与发布 | 上线准入清单、回归报告、域名发布版本 |

---

## 12. 风险、依赖与默认假设

| 风险 / 依赖 | 影响 | 处置（默认口径） |
| --- | --- | --- |
| 上游 `verified` 全为 `false`，正式内容包为空 | 应用无可展示卡片 | 采用 FR-3.4 预览／正式双包；正式包为空时以 golden 350 题开放练习并显示明确状态，不显示空白页 |
| 源 PDF 为内部培训资料 | 外泄合规风险 | 全部内容需登录鉴权 + 签名 URL 或同源代理；禁止公开读、禁止第三方公开 CDN、禁止生成公开分享链接 |
| 服务器未开启 HTTP Range | PDF.js 退化为整文件下载，7 MB 级文件首屏慢 | 部署检查项强制验证 206 分段响应；未通过不进入 M5 |
| 移动端 PDF 渲染内存占用 | 长文档连续滚动卡顿或崩溃 | 仅保留视口 ±3 页渲染层，其余释放；失败时切换页图缓存降级通道 |
| golden 与生成题字段结构不一致 | 导入失败或判题错误 | §3.3 归一化层 + 单测，禁止客户端推断 |
| 全量页图约 277 MB | 存储与生成成本 | 页图为可选降级产物，按 `keep` 页优先生成（约 1,000 页 / 57 MB），按单元懒加载 |
| 自有账号体系需自行实现 | 登录与找回密码工作量 | 采用邮箱/手机号 + 密码 + HttpOnly 会话；后续接第三方登录只需扩展 `auth_provider` |
| 上游数据契约已冻结 v1.0 | 应用不得反向要求上游改字段 | 所有适配在应用侧归一化层完成 |

---

## 附录 A：上游字段 → 应用字段映射速查

| 应用字段 | 上游来源 |
| --- | --- |
| `course.unit_id / level / name / source_pdf / pages / sha256` | `manifest.unit_id / level / path / path / pages / sha256`（`name` 取文件名去序号与扩展名） |
| `course.pdf_url` | 由 `manifest.path` 经内容管道部署到服务器受保护目录，鉴权后取流 |
| `knowledge_card.*` | `knowledge/<等级>/<unit>.md` 的 `## kb-...` 条目 + 正文分段 |
| `question.*`（生成题） | `questions/<等级>/<unit>.jsonl` 同行字段 |
| `question.*`（真题） | `questions/golden/golden_raw.jsonl` 的 `golden_id → q_id`，`options`/`answer` 经 §3.3 归一化 |
| `content_release.source_hashes` | 本次同步涉及的上游文件与原 PDF 的 SHA-256 清单 |
| 页码深链目标页 | `knowledge_card.source_pages` 或 `question.source_pages[0]`（缺失时经 `source_kb_id` 回查） |
| 页图缓存 URL 规则（降级用） | `work/<unit>/pages/p<三位页号>.jpg` → 服务器路径 `pages/<unit_id>/<page>.jpg` |

## 附录 B：`exam-app/` 目录约定

```
exam-app/
├── README.md                 # 目录用途、与主仓库关系、开发入口
├── docs/
│   ├── PRD-v1.0.md           # 历史基线（已由 v1.1 取代）
│   └── PRD-v1.1.md           # 本文档（现行需求基线）
└── src/                      # 代码统一落位
    ├── pipeline/             # 内容同步管道、归一化、PDF 部署（Python）
    ├── server/               # FastAPI 用户数据服务、事件流、冲突裁决、PDF 鉴权取流
    ├── web/                  # Vue 3 + Vite 响应式前端、PdfViewer、SourceLink
    └── tests/                # 纯函数单测、数据一致性测试、溯源与响应式验收
```

本目录与主仓库的 `knowledge/`、`questions/`、`pdfs/`、`scripts/` 保持只读消费关系：应用代码不修改上游产物，上游产物变更通过 FR-3 内容同步管道单向流入。
