# 第 1 份任务说明（shard-01）
- 页数权重：530 页；课件 6 个；挂载真题 g-01（pdfs/初级/28-练习题.pdf，文本通道）
- 分支约定：`shard-01/<unit_id>`，一个课件一个 PR；不动他人文件。
- 产出位置：`knowledge/<等级>/<unit_id>.md`、`questions/<等级>/<unit_id>.jsonl`、`admission/<unit_id>.jsonl`。
- 自检：`python3 scripts/validate.py --unit <unit_id>` 全绿后提交。

| unit_id | 等级 | 课件 | 页数 |
| --- | --- | --- | --- |
| u-001 | 初级 | `pdfs/初级/1-项目管理.pdf` | 75 |
| u-020 | 初级 | `pdfs/初级/25-新增-软件测试管理.pdf` | 33 |
| u-034 | 初级 | `pdfs/初级/32-新增-基础设施运维管理-第1部分-IT设备运维管理介绍-开放平台设备.pdf` | 91 |
| u-038 | 初级 | `pdfs/初级/33-修改-IT运维管理最佳实践（ITIL）-无录制需求.pdf` | 212 |
| u-054 | 中级 | `pdfs/中级/4-新增-变更管理与生产活动管理-无需录制.pdf` | 64 |
| u-061 | 高级 | `pdfs/高级/2-高级-必修-企业级业务架构进阶20250611.pdf` | 55 |

## 真题任务（g-01）

解析 `pdfs/初级/28-练习题.pdf` 全部 50 题为 JSONL（题干/选项/答案/解析），标记 `origin: source`；缺答案或解析矛盾的题隔离到 `questions/golden/quarantine/`，不入正式库。
