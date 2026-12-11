# 第 2 份任务说明（shard-02）
- 页数权重：545 页；课件 7 个；挂载真题 g-02（pdfs/初级/29-练习题.pdf，文本通道）
- 分支约定：`shard-02/<unit_id>`，一个课件一个 PR；不动他人文件。
- 产出位置：`knowledge/<等级>/<unit_id>.md`、`questions/<等级>/<unit_id>.jsonl`、`admission/<unit_id>.jsonl`。
- 自检：`python3 scripts/validate.py --unit <unit_id>` 全绿后提交。

| unit_id | 等级 | 课件 | 页数 |
| --- | --- | --- | --- |
| u-015 | 初级 | `pdfs/初级/22-新增-技术平台应用（中级）.pdf` | 98 |
| u-023 | 初级 | `pdfs/初级/27-安全需求分析及安全方案设计.pdf` | 25 |
| u-036 | 初级 | `pdfs/初级/32-新增-基础设施运维管理-第3部分-机房配电制冷基础设施设备.pdf` | 43 |
| u-043 | 初级 | `pdfs/初级/5-人工智能202611.pdf` | 66 |
| u-053 | 中级 | `pdfs/中级/35-业务需求分析设计.pdf` | 55 |
| u-055 | 中级 | `pdfs/中级/5-新增-金融信息安全与合规管理实践-无录制需求.pdf` | 183 |
| u-057 | 中级 | `pdfs/中级/7-项目管理.pdf` | 75 |

## 真题任务（g-02）

解析 `pdfs/初级/29-练习题.pdf` 全部 50 题为 JSONL（题干/选项/答案/解析），标记 `origin: source`；缺答案或解析矛盾的题隔离到 `questions/golden/quarantine/`，不入正式库。
