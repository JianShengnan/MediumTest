# 第 6 份任务说明（shard-06）
- 页数权重：548 页；课件 8 个；挂载真题 g-06（pdfs/高级/1-练习题.pdf，文本通道）
- 分支约定：`shard-06/<unit_id>`，一个课件一个 PR；不动他人文件。
- 产出位置：`knowledge/<等级>/<unit_id>.md`、`questions/<等级>/<unit_id>.jsonl`、`admission/<unit_id>.jsonl`。
- 自检：`python3 scripts/validate.py --unit <unit_id>` 全绿后提交。

| unit_id | 等级 | 课件 | 页数 |
| --- | --- | --- | --- |
| u-003 | 初级 | `pdfs/初级/11-数字金融建设.pdf` | 62 |
| u-010 | 初级 | `pdfs/初级/18-综合经营公司一司一策信息科技工作方案.pdf` | 28 |
| u-012 | 初级 | `pdfs/初级/2-科技安全合规及监管遵从.pdf` | 111 |
| u-019 | 初级 | `pdfs/初级/25-新增-版本管理.pdf` | 19 |
| u-032 | 初级 | `pdfs/初级/31_新增_信息系统运维管理应用实践-第1部分-kylinLinu高级.pdf` | 83 |
| u-033 | 初级 | `pdfs/初级/31_新增_信息系统运维管理应用实践_第4部分-中间件.pdf` | 51 |
| u-056 | 中级 | `pdfs/中级/6-新增-云平台与大数据运维管理实践-有录制需求.pdf` | 124 |
| u-059 | 中级 | `pdfs/中级/9-网络安全.pdf` | 70 |

## 真题任务（g-06）

解析 `pdfs/高级/1-练习题.pdf` 全部 50 题为 JSONL（题干/选项/答案/解析），标记 `origin: source`；缺答案或解析矛盾的题隔离到 `questions/golden/quarantine/`，不入正式库。
