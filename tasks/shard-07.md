# 第 7 份任务说明（shard-07）
- 页数权重：536 页；课件 7 个；挂载真题 g-07（pdfs/高级/2-练习题.pdf，文本通道）
- 分支约定：`shard-07/<unit_id>`，一个课件一个 PR；不动他人文件。
- 产出位置：`knowledge/<等级>/<unit_id>.md`、`questions/<等级>/<unit_id>.jsonl`、`admission/<unit_id>.jsonl`。
- 自检：`python3 scripts/validate.py --unit <unit_id>` 全绿后提交。

| unit_id | 等级 | 课件 | 页数 |
| --- | --- | --- | --- |
| u-007 | 初级 | `pdfs/初级/15-数据共享与赋能.pdf` | 60 |
| u-009 | 初级 | `pdfs/初级/17-境外科技支持.pdf` | 73 |
| u-017 | 初级 | `pdfs/初级/23-总行应用项目全流程管理实践.pdf` | 46 |
| u-022 | 初级 | `pdfs/初级/27-安全开发培训课程.pdf` | 40 |
| u-026 | 初级 | `pdfs/初级/28-初级-必修-商业银行基础业务概论20250611.pdf` | 86 |
| u-048 | 中级 | `pdfs/中级/1-中级-必修-商业银行基础业务概论20250611.pdf` | 120 |
| u-058 | 中级 | `pdfs/中级/8-科技安全合规及监管遵从.pdf` | 111 |

## 真题任务（g-07）

解析 `pdfs/高级/2-练习题.pdf` 全部 50 题为 JSONL（题干/选项/答案/解析），标记 `origin: source`；缺答案或解析矛盾的题隔离到 `questions/golden/quarantine/`，不入正式库。
