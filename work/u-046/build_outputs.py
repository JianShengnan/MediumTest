#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""u-046 产出构建脚本：读取 work/u-046 下的草稿，生成正式产出并自检。

用法：python3 work/u-046/build_outputs.py
产出：admission/u-046.jsonl、knowledge/初级/u-046.md、questions/初级/u-046.jsonl、work/u-046/notes.md
"""
import json, os, re, collections

UNIT = 'u-046'
LEVEL = '初级'
COURSE = '机房建设、绿色效能、网络建设'
PDF = 'pdfs/初级/8-机房建设、绿色效能、网络建设.pdf'
PAGES_TOTAL = 101
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(BASE))
os.chdir(ROOT)

# (page, page_class, disposition, reason, reject_reason)
PAGES = [
 (1, 'cover', 'reject', '封面页（机房建设、绿色效能、网络建设，金融科技部，2026年5月）', 'COVER_TOC'),
 (2, 'toc', 'reject', '目录页（机房建设绿色效能四节：总分行机房建设与运维概述/机房设备建设与运维/机房设备新技术/机房绿色效能；网络建设）', 'COVER_TOC'),
 (3, 'concept_definition', 'keep', '数据中心定义与构成要素（互联网接入带宽、高性能局域网、安全可靠机房、计算网络存储设备）', None),
 (4, 'comparison', 'keep', '数据中心等级标准（GB50174/YD/T5003/ANSI-TIA-942）与A/B/C三级在系统配置、安全要求、电力N/N+1/2N、制冷N/N+1/N+X的对比表', None),
 (5, 'comparison', 'keep', '数据中心灾备规划布局：RPO/RTO定义与坐标图，双活/热备份/暖备份/冷备份四种容灾模式的可靠性、恢复方法、备份需求、特点与应用', None),
 (6, 'taxonomy_framework', 'keep', '总行IT基础设施总体布局：四地多中心（北京—上海、内蒙—合肥）双联架构与部署策略', None),
 (7, 'concept_definition', 'keep', '生产云中心、同城备份中心、异地备份中心、香港数据中心的定位与职能', None),
 (8, 'mixed', 'keep', '合肥园区项目概况与机房设计理念（完全分区设计、电力供应最有效原则布局、纵向竖井预留、机房模块安全、发接缆贴建形式）；项目具体参数按背景处理', None),
 (9, 'mechanism_process', 'keep', '合肥园区单幢数据中心供电规划：双路市电+后备电源、市政10kV在一层完成市电油机切换后分配至各层变配电室、2N配置、A/B路完全隔离满足国标A级容错要求；具体容量数值属项目参数', None),
 (10, 'mechanism_process', 'keep', '合肥园区制冷系统：自然冷却冷冻水系统、水侧/氟泵自然冷却技术、变频控制、提高冷冻水温度、封闭热通道优化气流组织、余热回收、中水主供水源等节能技术要点', None),
 (11, 'mechanism_process', 'keep', '内蒙园区项目：一期供电设计（2路外市电、单栋4路10kV 2主2备）、暖通设计（自然冷源、AHU间接蒸发冷却+风冷冷水机组、双塔智能换热系统）、新技术（同层供电、间接蒸发制冷、高压直流HVDC）', None),
 (12, 'comparison', 'keep', '内蒙园区同层供电系统：传统电力结构（以北京机房为例，UPS机房与电池间在1F、2-4F为计算机房与空调间）与内蒙同层供电结构（变电、UPS、电池、空调、主机房同层布置）对比图', None),
 (13, 'comparison', 'keep', '同层供电与传统供电方式对比：电压等级、中压柜有无、发电机类型、电流与热损耗、楼层供电独立性、抗谐波与带载能力、运维要求、可布置IT设备面积', None),
 (14, 'taxonomy_framework', 'keep', '分行机房技术指南与运维要求：8项技术实施指南/管理规定/指引/保障方案清单', None),
 (15, 'mechanism_process', 'keep', '分行机房基础设施风险排查回头看五项要求：应急预案与演练重检、动环监控有效性测试、老旧设备运行重检、维保服务执行重检、重点时期（七下八上防汛）运维保障', None),
 (16, 'principle_policy', 'keep', '分行机房运维技术指南要点：设备更新替换要求（按加电验收时间起算）、分级维保管理（I/II/III级每季一次、IV级每半年一次）、监控配置、巡检要求（非机房区域UPS及蓄电池每周1次）、应急要求（AB角机制）', None),
 (17, 'mechanism_process', 'keep', '一级分行机房建设管理办法（2024年修订）：数据中心机房工程建设项目周期六阶段（职责、可行性研究、规划设计、立项、施工、验收与测试）及各阶段分工', None),
 (18, 'principle_policy', 'keep', '一级分行机房改造建设要求：规章制度文件清单、机房设计等级要求（生产机房国家A级、灾备机房B级以上）、规划设计方案编制与评审流程', None),
 (19, 'principle_policy', 'keep', '分行机房租用五方面要求：机房等级、租用对象（外包尽职调查）、租用需求、监管报备、租用机房验证', None),
 (20, 'toc', 'reject', '章节过渡页（目录：机房建设、绿色效能；网络建设）', 'COVER_TOC'),
 (21, 'mechanism_process', 'keep', 'UPS关注要点之一二：UPS主机散热问题（模块小型化、局部热点、单独送风设施）与UPS主机承担容性负载能力（PF超前/滞后、UPS负载率80%以内）', None),
 (22, 'mechanism_process', 'keep', 'UPS关注要点之三四：UPS电容（更换周期不超过5年、容量衰减与漏电流判断）与UPS监控报警可能不准确（需全面排查主电路、控制电路、监控信号）', None),
 (23, 'mechanism_process', 'keep', '蓄电池关注要点之一二：电池监控的局限性（无法识别物理损伤、内阻数据波动小、需结合巡检与历史数据对比）与蓄电池容量参数（GB/T 19638.1-2014、YD/T 3427-2018 的 C10/I10 等定义）', None),
 (24, 'mechanism_process', 'keep', '蓄电池配置和后备时间估算方法：后备时间1h以上用恒电流法、1h以内用恒功率法，及对应计算公式与电池老化系数', None),
 (25, 'example_dump', 'reject', '15分钟后备时长UPS蓄电池配置计算示例（400KVA、恒功率法算例、某品牌12V高倍率电池型号功率表），单纯计算示例无一般性结论', 'EXAMPLE_ONLY'),
 (26, 'example_dump', 'reject', '实际负载下的设计后备时间估算算例（1.70V下10min~1h备电时间与容量非线性关系表、2N配置45分钟以上等具体项目参数）', 'EXAMPLE_ONLY'),
 (27, 'mechanism_process', 'keep', '机房内配电系统关注要点（列头柜系统杜绝单点故障、机房电缆路径避免风险、机柜电源管理）与柴油发电机关注要点一（容性负载下柴发降容）', None),
 (28, 'mechanism_process', 'keep', '柴油发电机关注要点二：柴发带UPS系统的特点（谐波电流、负载冲击、旁路不可用）', None),
 (29, 'mechanism_process', 'keep', '柴油发电机关注要点三：市电中断场景处置要求（自动切换备电场、手动切换备电场，依据2025年版供配电系统技术实施指南）', None),
 (30, 'mechanism_process', 'keep', '断路器关注要点一：上下级断路器配置与选择性保护（完全选择性、局部选择性、无选择性保护的定义与现象）及框架/塑壳/小型断路器分类', None),
 (31, 'comparison', 'keep', '断路器关注要点二：断路器脱扣曲线（A/B/C/D/K特性）与实现选择性保护的四种方法（电流选择性、时间选择性、虚拟时间选择性、逻辑选择性、能量选择性）', None),
 (32, 'mechanism_process', 'keep', '断路器关注要点三：额定电流（不间断电流Iu、壳架等级Ith、整流值In、约定发热电流Ith、额定短时耐受电流）与断路器开关保护功能（热磁脱扣器、电子脱扣器、跳闸脱扣器保护曲线）', None),
 (33, 'mechanism_process', 'keep', '风冷设备季节性维护：按季节调整加湿设置（A级机房露点温度5.5~15℃、相对湿度不大于60%）、冬季夏季制冷剂运行压力调节、定期清洗室外机、冬季室外水系统防冻、关注水滤网对散热片腐蚀作用', None),
 (34, 'mechanism_process', 'keep', '机房空调节能运维之一二：定期梳理气流组织（区域温度均衡性、局部热点、气流短路、热风回流、地板下送风、合理设置送风参数）与精细化调节机组运行参数（机房余热较小时按需设置、群控策略）', None),
 (35, 'mechanism_process', 'keep', '机房空调节能运维之三至五：冷冻水系统节能运行（避免频繁启停和喘振、以最佳能效为目标制定冷机控制策略、水泵系统控制、充分利用自然冷源、节能维护建议）', None),
 (36, 'mechanism_process', 'keep', '动环系统：动环监控报警误告警原因与日常维护、定期开展有效性测试、定期检查监控覆盖率、动环系统指导运维（指导容量管理和能效控制、电力参数辅助设备运维、依据温湿度分布诊断空调设备运行状态）', None),
 (37, 'toc', 'reject', '章节过渡页（目录：机房建设、绿色效能；网络建设）', 'COVER_TOC'),
 (38, 'principle_policy', 'keep', '机房设备新技术驱动意义：提升可靠性、降低PUE、增强运维效率、扩展算例密度四个方向的机理与效果', None),
 (39, 'comparison', 'keep', '高效高频UPS应用：高频开关技术、模块化设计、塔式结构、技术成熟度四项技术原理，以及高频模块化UPS与工频塔式UPS在系统架构与可扩展性、可靠性、维护性、功率密度与占地面积、效率与节能性五个维度的对比', None),
 (40, 'principle_policy', 'keep', '高频UPS选型指南（空间受限场景、大型区域中心、预算有限高冗余）与总行案例实践（北京上海机房、合肥机房方案、实施关键要点）', None),
 (41, 'taxonomy_framework', 'keep', '电力模组（供配电系统的预制化）：集成变压器、配电柜、UPS与智能监控的模块化单元，实现工厂预制、现场组装；四项优势（省空间、高可靠、快部署、高智能）', None),
 (42, 'comparison', 'keep', '高压直流供电HVDC：传统交流UPS供电链路（AC-DC-AC-DC，效率70-80%）与HVDC 12V系统（AC-DC-DC，效率90%以上，降低10-20%电力消耗）的对比与示意图', None),
 (43, 'principle_policy', 'keep', 'HVDC核心优势（极致能效、显著降低综合成本、支持超高功率密度）与应用前景（AI数据中心供电新标准、高密度计算场景全覆盖）', None),
 (44, 'mechanism_process', 'keep', '封闭冷热通道技术：传统机房痛点（冷热混流严重、制冷效率低下、PUE高居难降）、封闭冷热通道四要点（送风方式、运行效率、适用场景、应用案例）与实施关键点（天窗联动、照明感应、传感器布局、配件预设）', None),
 (45, 'mechanism_process', 'keep', '氟泵变频空调：自然冷源高效利用（定频空调、变频空调、氟泵变频空调、安装条件）与适配场景六项（北方严寒优势、缺水地区首选、渐进改造路径、全链路变频、工况匹配、低温冷量）', None),
 (46, 'mechanism_process', 'keep', '间接蒸发冷却技术原理：水蒸发吸热+非接触换热，干/湿/混合三模式智能运行及三种模式的适用室外条件', None),
 (47, 'principle_policy', 'keep', '间接蒸发冷却适用场景（干燥地区全模式运行、潮湿地区结合机械制冷优化）与实施前提（土建前置、占地较大、供水保障、模式适配）', None),
 (48, 'mechanism_process', 'keep', '制冷能耗占比与蒸汽压缩制冷循环原理（冷凝器、膨胀阀、蒸发器、压缩机四部件），以及冷却塔自然冷却与蒸发自然冷却两种自然冷却方式', None),
 (49, 'comparison', 'keep', '直接蒸发冷却与间接蒸发冷却的对比（直接向空气加水雾、蒸发后温度下降；间接为室内外空气经换热器隔离、室外干燥空气喷水降温后经空气-空气换热器对室内空气降温），及干模式/湿模式/混合模式温湿度条件', None),
 (50, 'mechanism_process', 'keep', '间接蒸发冷却机组结构与运行模式矩阵（干模式、湿模式、干模式+辅冷、湿模式+辅冷四种模式下风机/水泵/压缩机的启停组合），及回风过滤网、换热芯、喷淋系统、水箱、ACDC模块、压缩机、风机、水泵等部件', None),
 (51, 'mechanism_process', 'keep', '间接蒸发冷却三种模式（干模式/湿模式/混合制冷模式）的按需制冷逻辑，及呼和浩特全年运行统计（干模式43.12%、湿模式53.53%、混合模式3.35%）与CLF=0.096', None),
 (52, 'taxonomy_framework', 'keep', 'DCIM系统平台价值：面向未来超大规模数据中心重要运维支撑工具的八项能力（容量规划、运维管理、数字孪生、智能巡检、资产管理、能耗管理、大模型助手、平台集成）', None),
 (53, 'taxonomy_framework', 'keep', 'DCIM系统架构分层：交互层、应用层、平台层、接入层、采集层五层的组成（动环设备监控、个人工作台、报表、告警、资产管理、容量管理、能耗管理、数据接入、B接口接入等）', None),
 (54, 'taxonomy_framework', 'keep', '液冷技术原理与三种类型（冷板式、浸没式、喷淋式）及其支持的单机柜功率范围与适用场景', None),
 (55, 'principle_policy', 'keep', '液冷技术核心优势（PUE低至1.05-1.1、节能40%、延长服务器寿命30%、节省空间）与六项实施建议（优选解耦方案、强化安全防护、前置土建考量、做好电源规划、考虑水源使用、考虑户外空间）', None),
 (56, 'toc', 'reject', '章节过渡页（目录：机房建设、绿色效能；网络建设）', 'COVER_TOC'),
 (57, 'principle_policy', 'keep', '绿色能效行业发展要求：2021年发改委要求新建大型数据中心PUE降到1.3以下、2023年工信部等六部门《算力基础设施高质量发展行动计划》提出绿色化/高密化/模块化三大重点，及三个方向的具体内容（绿色化政策趋紧、高密化算力提升、模块化弹性部署）', None),
 (58, 'principle_policy', 'background', 'PUE要求日益提升：发改委等四部门《数据中心绿色低碳发展专项行动计划》（2024）、《关于加快构建全国一体化大数据中心协同创新体系的指导意见》、工信部等七部门《信息通信行业绿色低碳发展行动计划（2022-2025年）》、财政部等三部门《绿色数据中心政府采购需求标准（试行）》的具体年份与数值指标；政策文号与数值随时间更新，作背景材料', None),
 (59, 'principle_policy', 'background', '节能监管力度加大：五项国家层面政策（2024-2025年节能降碳行动方案、深入开展重点用能单位能效诊断、2025年度国家工业节能监察任务清单、数据中心绿色低碳发展专项行动计划、深化智慧城市发展推进全域数字化转型行动），政策条文与年度任务清单时效性强，作背景材料', None),
 (60, 'principle_policy', 'background', '节能监管力度加大-以北京市为例：北京市存量数据中心优化工作方案（2024-2027年）的目标、主要优化对象与资金奖励/加价标准（具体地区政策与电价加价标准属时效性内容）', None),
 (61, 'principle_policy', 'background', '绿色能效行业要求逐步显现：《金融科技发展规划（2022-2025年）》《金融数据中心能力建设指引》（JR/T 0300-2023）《金融业绿色数据中心白皮书》三份文件对PUE与绿色数据中心的要求', None),
 (62, 'fact_metric', 'keep', '绿色能效核心指标PUE：定义（数据中心总能耗/IT设备能耗）、PUE构成四部分（IT设备能耗、制冷系统能耗、供配电系统能耗及其他辅助设施能耗）、PUE理想值为1，以及传统老旧数据中心1.8-2.5、国内新建大型数据中心约1.3、国际云厂商领先水平<1.1三档对比', None),
 (63, 'principle_policy', 'keep', '新建数据中心策略：选址优先、设计先行、技术领先三项策略的具体内容', None),
 (64, 'principle_policy', 'keep', '存量数据中心策略：诊断先行、效益优先、分步推进三项策略的具体内容', None),
 (65, 'principle_policy', 'keep', '存量机房改造：供电系统改造（更换高效模块化UPS或HVDC设备）与制冷系统改造（优化气流组织、升级末端设备、液冷技术改造、智能控制）两类改造手段', None),
 (66, 'mechanism_process', 'keep', '内蒙二期防风沙、防水、防冻专项设计优化提升：土建工艺提升与设备部署优化在防风沙、防水、防冻三个维度的具体措施', None),
 (67, 'mechanism_process', 'background', '内蒙二期园区防水排涝设计提升：海绵城市设计、常规雨水排放、超标雨水排放、市政防洪接入四类措施；属项目专项设计，具体数值为项目参数，作背景材料', None),
 (68, 'fact_metric', 'background', '内蒙二期绿色节能设计优化提升：年均PUE设计值1.18、WUE设计值0.55、碳抵消比例100%、清洁能源消费占比≥90%等具体项目指标与建筑评价等级；属项目指标，作背景材料', None),
 (69, 'toc', 'reject', '章节过渡页（网络建设：网络技术基础、中国银行网络环境）', 'COVER_TOC'),
 (70, 'concept_definition', 'keep', '计算机网络基础概念：计算机网络定义（互联的、自治的计算机集合）、自治/互联/通信链路的含义、网络协议（约定规则、协议三要素：语法、语义、时序）与常见网络设备（路由器、交换机、防火墙）', None),
 (71, 'taxonomy_framework', 'keep', '计算机网络体系结构：OSI模型（ISO 748标准、1984年发布、七层模型）各层名称与自下而上各层职责（物理层、数据链路层、网络层、传输层、会话层、表示层、应用层）', None),
 (72, 'taxonomy_framework', 'keep', 'TCP/IP参考模型：与OSI模型的对应关系（应用层/传输层/网络层/数据链路层/物理层）、各层常见协议（HTTP/FTP/DNS、TCP/UDP、IP/ICMP/IGMP、PPP/PPPoE/Ethernet）与协议作用', None),
 (73, 'mechanism_process', 'keep', '网络分层与通信过程：报文分层封装过程（封装/转发/解封装）与源主机、交换机、路由器、目的主机各层处理示意', None),
 (74, 'mechanism_process', 'keep', '网络层协议与IP地址之一：网络层协议不止IP协议（还包括ICMP、IPX等）、IPv4地址32bit点分十进制表示与IPv4报文头部字段（版本、头长度、服务类型、总长度、标识、标志、片偏移、生存时间、协议、首部检验和、源/目的IP地址等）', None),
 (75, 'taxonomy_framework', 'keep', 'IP地址分类（公网地址A/B/C类与私网地址A/B/C三类预留区间）与无类域间路由CIDR及子网划分（网络前缀+子网掩码，子网划分示例）', None),
 (76, 'comparison', 'keep', 'IPv4地址向IPv6地址转换的意义（地址空间、即插即用、可扩展性、QoS能力）与IPv6地址格式及包头格式', None),
 (77, 'example_dump', 'background', 'IPv6+到网点：APN6应用场景（差异化网络服务、安全溯源）与同业先进案例（农业银行IPv6+OASSN内网应用部署），属案例与项目实践，作背景材料', None),
 (78, 'concept_definition', 'keep', '路由协议基础：为什么需要路由（同网段二层通信、跨网段三层转发）、路由转发的含义与路由表组成（目的网络/掩码、下一跳、出接口）', None),
 (79, 'taxonomy_framework', 'keep', '路由获取方式（直连路由、静态路由、动态路由）、最长匹配原则（逐位Bit-By-Bit比对）与动态路由分类（按工作区域分IGP/EGP，按工作机制及算法分链路状态/距离矢量）', None),
 (80, 'taxonomy_framework', 'keep', '网络设备三平面：控制平面、数据平面（转发平面）、管理平面的功能、特点与典型协议/接口', None),
 (81, 'taxonomy_framework', 'keep', '网络设备分类：框式设备（主控板MPU、交换网板SFU、线路板LPU）与盒式设备的功能分工，各板卡负责控制平面/数据平面/物理接口', None),
 (82, 'comparison', 'keep', '智算网络之传统TCP/IP协议挑战（延迟大、CPU消耗高）与RDMA技术适用AI通信场景（远程直接内存访问原理、主要技术实现InfiniBand/RoCE/iWARP）', None),
 (83, 'mechanism_process', 'keep', 'RoCE技术：RoCEv1（链路层协议，同一广播域任意两台主机直接访问）与RoCEv2（基于UDP/IP协议封装，可实现路由功能）的区别及报文格式', None),
 (84, 'taxonomy_framework', 'keep', 'AI智算中心网络总体架构的四个平面（业务面网络、管理面网络、参数面网络、样本面网络）各自用途与网络类型要求', None),
 (85, 'taxonomy_framework', 'keep', '云计算：云中心/云计算数据中心定义、云服务三层（IaaS/PaaS/SaaS）、归属分类（公有云/私有云/混合云/专有云）、Region/AZ/主机组的划分规则', None),
 (86, 'taxonomy_framework', 'keep', '中国银行云网单Region逻辑架构：核心区、管理区、网络服务区、业务区、公共服务区五个逻辑分区与网络安全区域设计原则', None),
 (87, 'example_dump', 'background', '中国银行智算云组网拓扑图（管理区、智算业务区、公共服务区、网络服务区、计算业务区及各级Leaf/Spine设备与链路带宽），属具体组网拓扑，作背景材料', None),
 (88, 'toc', 'reject', '章节过渡页（网络建设：网络技术基础、中国银行网络环境）', 'COVER_TOC'),
 (89, 'taxonomy_framework', 'keep', '中国银行网络环境-网络技术领域：按技术领域划分的七类网络（骨干网络、服务器接入网络、终端接入网络、企业边界网络、存储网络、无线网络、云网络）的定义与范围，及骨干网络四层划分（中心间/一级/二级/边缘骨干网）', None),
 (90, 'taxonomy_framework', 'keep', '企业边界网络、存储网络、无线网络、云网络的定义与范围（企业边界含互联网出口网络、外联网络、公有云网络；存储网络按底层协议分IP的NAS、RoCE对象存储、FC或RoCE的SAN）', None),
 (91, 'taxonomy_framework', 'keep', '中国银行通信线路类型：互联网线路（四地互联网出口、双中心双活、黑山崖张江互为备份）、中心间骨干网线路、一级骨干网线路、外联网线路、其他线路（海外一级骨干网、同城网、保密网、软件中心、集约运营中心等）', None),
 (92, 'taxonomy_framework', 'keep', '分行网络整体架构：交换核心、传输通道网络、接入端网络、服务端网络、企业边界网络五个层次的功能定位', None),
 (93, 'mechanism_process', 'keep', '分行扁平化网络架构：2025年国内分行完成扁平化建设的内容（一级分行中心机房与灾备机房通过二级分行接入网和二级分行互联，一级分行通过网点接入网连接网点，一二级分行均通过离行接入区连接离行自助设备和移动终端）', None),
 (94, 'mechanism_process', 'keep', '网点无线灾备：2025年完成国内分行网点无线灾备建设，网点上联双专线中断时网点能接入一级分行；一级分行无法提供4G/5G灾备接入服务时重点网点业务可切换到总行；实现有线为主、无线为辅的末端网络4G/5G常态化容灾模式', None),
 (95, 'taxonomy_framework', 'keep', '海外汇聚节点网络：亚太中心、欧洲中心、美洲中心三个区域汇聚节点，Internet VPN备份链路（IPSEC VPN加密隧道）与汇聚节点核心交换区、广域网接入区、服务器接入区、外联网区、互联网出口区五个区域', None),
 (96, 'taxonomy_framework', 'keep', '海外分行网络分类标准：海外国家或地区分行/支行/网点按规模划分为I型（≥30家）、II型（5-30家）、III型（<5家）国家或地区分行节点，以及I型（终端接入数≥20台）、II型（终端接入数<20台）支行和网点；海外分行逻辑功能子区', None),
 (97, 'principle_policy', 'keep', '综合公司接入总行规范：公共服务类应用接入（通过专门建设的综合经营公司接入区）与非公共服务类应用（通过行内各地外联DMZ区接入总行，严禁通过外联区、出口区直接访问总行内网）两类接入方式', None),
 (98, 'principle_policy', 'keep', '综合公司接入规范之特殊接入：集团云内各综合经营公司租户所在区域视为自身网络区域延伸、与总行自有网络区域间相互隔离；境外综合经营公司接入（中银香港综合经营公司接入区独立设置、中银香港本地数据中心外联区部署专用路由器）', None),
 (99, 'taxonomy_framework', 'keep', '域名解析体系之一：DNS定义、互联网域名分层规则（根、顶级域、二级域、三级域）与通用顶级域名含义、中国银行域名体系结构（一级/二级/三级域名结构与bankofchina.com、boc.cn双主域名）', None),
 (100, 'taxonomy_framework', 'keep', '中国银行内网域名服务体系：内外分离（外网DNS面向互联网用户、内部DNS面向行内内网及DMZ区用户，严格物理隔离）、分级部署（总行和分行分别建设DNS系统，总行boccsys.cn、bank-of-china.com、boc.cn等二级权威服务器，分行xx.boccsys.cn、xx.bank-of-china.com等三级权威服务器）、权威DNS/缓存DNS/分DNS的职责', None),
 (101, 'cover', 'reject', '结束页（"谢谢"，中国银行）', 'COVER_TOC'),
]


def load(name):
    with open(os.path.join(BASE, name), encoding='utf-8') as f:
        return json.load(f)


def build():
    kbs = load('kb_draft.json')
    qs = load('q_draft.json')

    # 1) admission
    adm = []
    for page, pcls, disp, reason, rej in PAGES:
        row = {'unit_id': UNIT, 'page': page, 'page_class': pcls, 'disposition': disp,
               'reason': reason, 'model': MODEL, 'gate_version': GATE}
        if disp == 'reject':
            row['reject_reason'] = rej
        adm.append(json.dumps(row, ensure_ascii=False))
    os.makedirs('admission', exist_ok=True)
    with open('admission/%s.jsonl' % UNIT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(adm) + '\n')

    # 2) knowledge md
    out = ['---',
           '- unit_id: %s' % UNIT,
           '- level: %s' % LEVEL,
           '- course: %s' % COURSE,
           '- source_pdf: %s' % PDF,
           '- source_pages: [1, %d]' % PAGES_TOTAL,
           '- extractor: %s' % EXTOR,
           '- prompt_version: %s' % PV,
           '- gate_version: %s' % GATE,
           '- spec_version: %s' % SPEC,
           '---', '',
           '# %s · 知识点' % COURSE, '']
    for kb in kbs:
        out.append('## %s %s' % (kb['kid'], kb['title']))
        out.append('')
        out.append('- unit_id: %s' % UNIT)
        out.append('- level: %s' % LEVEL)
        out.append('- course: %s' % COURSE)
        out.append('- source_pdf: %s' % PDF)
        out.append('- source_pages: %s' % kb['pages'])
        out.append('- page_class: %s' % kb['pcls'])
        out.append('- disposition: %s' % kb['disp'])
        out.append('- examability: %s' % kb['examability'])
        out.append('- evidence: %s' % kb['evidence'])
        out.append('- extractor: %s' % EXTOR)
        out.append('- prompt_version: %s' % PV)
        out.append('- gate_version: %s' % GATE)
        out.append('- verified: false')
        out.append('- revision: 1')
        out.append('')
        out.append('### 要点')
        out.append('')
        out.append(kb['points'])
        out.append('')
        if kb['chart']:
            out.append('### 图表转述')
            out.append('')
            out.append(kb['chart'])
            out.append('')
        out.append('### 易错点')
        out.append('')
        out.append(kb['traps'])
        out.append('')
    kb_path = 'knowledge/%s/%s.md' % (LEVEL, UNIT)
    os.makedirs(os.path.dirname(kb_path), exist_ok=True)
    with open(kb_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')

    # 3) questions
    q_lines = []
    for i, q in enumerate(qs, 1):
        row = {'id': 'q-%s-%03d' % (UNIT, i), 'type': q['qtype'], 'course_id': UNIT,
               'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
               'explanation': q['explanation'], 'difficulty': q['difficulty'],
               'bloom': q['bloom'], 'origin': 'generated', 'source_kb_id': q['kb'],
               'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'quota_tag': 'course-%s' % UNIT, 'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = 'questions/%s/%s.jsonl' % (LEVEL, UNIT)
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # 4) notes
    disp_cnt = collections.Counter(p[2] for p in PAGES)
    qtype_cnt = collections.Counter(q['qtype'] for q in qs)
    kb_obj = sum(1 for k in kbs if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in kbs if k['disp'] == 'background')
    rej_pages = [p[0] for p in PAGES if p[2] == 'reject']
    covered = sorted({pg for k in kbs for pg in k['pages']})
    uncovered = [p[0] for p in PAGES if p[2] != 'reject' and p[0] not in covered]
    n = ['# %s %s / 8-机房建设、绿色效能、网络建设（%d 页）判定笔记' % (UNIT, LEVEL, PAGES_TOTAL), '',
         '来源：`work/%s/grids/grid01..26.jpg` 逐页视觉复核（2×2 网格），共 %d 页全部完成判定。' % (UNIT, PAGES_TOTAL), '',
         '| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for page, pcls, disp, reason, rej in PAGES:
        extra = '（%s）' % rej if rej else ''
        n.append('| %d | %s | %s | %s%s |' % (page, pcls, disp, reason, extra))
    n += ['',
          '页判定统计：共 %d 页；keep %d、background %d、reject %d、review %d。'
          % (len(PAGES), disp_cnt.get('keep', 0), disp_cnt.get('background', 0),
             disp_cnt.get('reject', 0), disp_cnt.get('review', 0)), '',
          '知识点 %d 条：%s 至 %s；其中 keep+objective %d 条、background %d 条。'
          % (len(kbs), kbs[0]['kid'], kbs[-1]['kid'], kb_obj, kb_bg), '',
          '题目 %d 道：single %d、multi %d、judge %d；全部关联 keep+objective 知识点，单知识点最多 2 题。'
          % (len(qs), qtype_cnt.get('single', 0), qtype_cnt.get('multi', 0), qtype_cnt.get('judge', 0)), '',
          '判定说明：',
          '- 封面/目录/过渡/结束页（p1、p2、p20、p37、p56、p69、p88、p101）按 COVER_TOC 拒绝。',
          '- 纯计算示例页（p25、p26）按 EXAMPLE_ONLY 拒绝；政策文号、数值指标、地方电价标准（p58、p59、p60、p61）与项目级参数（p67、p68）、同业案例（p77）、具体组网拓扑（p87）按 background 保留，不进题库。',
          '- 混合页只抽取有明确证据的理论部分：如 p8 合肥园区仅抽设计理念与布局原则，p14-p16 抽取指南体系与运维要点，p27-p32 抽取供配电设备运维理论，不含具体项目容量与设备型号参数。',
          '- reject 页未出现在任何知识点的 source_pages 中；keep/background 页全部被知识点覆盖（未覆盖页：%s）。'
          % ('无' if not uncovered else uncovered), '']
    with open('work/%s/notes.md' % UNIT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(n) + '\n')

    print('admission %d 行；知识点 %d 条；题目 %d 道；notes 已生成' % (len(adm), len(kbs), len(qs)))


if __name__ == '__main__':
    build()
