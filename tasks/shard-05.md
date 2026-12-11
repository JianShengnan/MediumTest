# 第 5 份任务说明（shard-05）
- 页数权重：550 页；课件 8 个；挂载真题 g-05（pdfs/中级/3-练习题.pdf，文本通道）
- 分支约定：`shard-05/<unit_id>`，一个课件一个 PR；不动他人文件。
- 产出位置：`knowledge/<等级>/<unit_id>.md`、`questions/<等级>/<unit_id>.jsonl`、`admission/<unit_id>.jsonl`。
- 自检：`python3 scripts/validate.py --unit <unit_id>` 全绿后提交。

| unit_id | 等级 | 课件 | 页数 |
| --- | --- | --- | --- |
| u-004 | 初级 | `pdfs/初级/12-IT业务连续性管理.pdf` | 126 |
| u-016 | 初级 | `pdfs/初级/22-新增-技术平台应用（初级）.pdf` | 111 |
| u-025 | 初级 | `pdfs/初级/27-集团应用安全开发管理.pdf` | 32 |
| u-027 | 初级 | `pdfs/初级/3-网络安全.pdf` | 70 |
| u-047 | 初级 | `pdfs/初级/9-分行特色应用管理.pdf` | 21 |
| u-052 | 中级 | `pdfs/中级/3-中级-选修-企业级业务架构基础20250611.pdf` | 45 |
| u-062 | 高级 | `pdfs/高级/4-新增-运维监控与应急管理实战-无需录制.pdf` | 62 |
| u-064 | 高级 | `pdfs/高级/6-新增-智能运维管理最佳实践-无录制需求.pdf` | 83 |

## 真题任务（g-05）

解析 `pdfs/中级/3-练习题.pdf` 全部 50 题为 JSONL（题干/选项/答案/解析），标记 `origin: source`；缺答案或解析矛盾的题隔离到 `questions/golden/quarantine/`，不入正式库。
