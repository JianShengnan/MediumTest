# 第 4 份任务说明（shard-04）
- 页数权重：536 页；课件 7 个；挂载真题 g-04（pdfs/中级/2-练习题.pdf，文本通道）
- 分支约定：`shard-04/<unit_id>`，一个课件一个 PR；不动他人文件。
- 产出位置：`knowledge/<等级>/<unit_id>.md`、`questions/<等级>/<unit_id>.jsonl`、`admission/<unit_id>.jsonl`。
- 自检：`python3 scripts/validate.py --unit <unit_id>` 全绿后提交。

| unit_id | 等级 | 课件 | 页数 |
| --- | --- | --- | --- |
| u-005 | 初级 | `pdfs/初级/13-对公领域数字化转型与应用系统建设.pdf` | 148 |
| u-008 | 初级 | `pdfs/初级/16-业务运营管理领域智能化.pdf` | 60 |
| u-037 | 初级 | `pdfs/初级/32-新增-基础设施运维管理-第4部分-网络基础设施及关键技术课程.pdf` | 109 |
| u-039 | 初级 | `pdfs/初级/34-数据分析应用培训.pdf` | 79 |
| u-040 | 初级 | `pdfs/初级/35-数据管理培训.pdf` | 69 |
| u-042 | 初级 | `pdfs/初级/4-“十五五”金融科技规划整体介绍.pdf` | 45 |
| u-051 | 中级 | `pdfs/中级/2-中级-选修-产品统筹管理与协同研发流程20250611.pdf` | 26 |

## 真题任务（g-04）

解析 `pdfs/中级/2-练习题.pdf` 全部 50 题为 JSONL（题干/选项/答案/解析），标记 `origin: source`；缺答案或解析矛盾的题隔离到 `questions/golden/quarantine/`，不入正式库。
