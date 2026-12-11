# 第 3 份任务说明（shard-03）
- 页数权重：541 页；课件 7 个；挂载真题 g-03（pdfs/中级/1-练习题.pdf，文本通道）
- 分支约定：`shard-03/<unit_id>`，一个课件一个 PR；不动他人文件。
- 产出位置：`knowledge/<等级>/<unit_id>.md`、`questions/<等级>/<unit_id>.jsonl`、`admission/<unit_id>.jsonl`。
- 自检：`python3 scripts/validate.py --unit <unit_id>` 全绿后提交。

| unit_id | 等级 | 课件 | 页数 |
| --- | --- | --- | --- |
| u-002 | 初级 | `pdfs/初级/10-科学合理简洁高效的集团战略方向科技投入保障体系.pdf` | 25 |
| u-011 | 初级 | `pdfs/初级/19-项目管理知识体系指南.pdf` | 169 |
| u-028 | 初级 | `pdfs/初级/30-业务需求编写与实务.pdf` | 76 |
| u-029 | 初级 | `pdfs/初级/31-信息系统运维管理应用实践-第3部分-数据库方向.pdf` | 44 |
| u-044 | 初级 | `pdfs/初级/6-隐私计算技术与应用.pdf` | 60 |
| u-046 | 初级 | `pdfs/初级/8-机房建设、绿色效能、网络建设.pdf` | 101 |
| u-050 | 中级 | `pdfs/中级/11-人工智能202611.pdf` | 66 |

## 真题任务（g-03）

解析 `pdfs/中级/1-练习题.pdf` 全部 50 题为 JSONL（题干/选项/答案/解析），标记 `origin: source`；缺答案或解析矛盾的题隔离到 `questions/golden/quarantine/`，不入正式库。
