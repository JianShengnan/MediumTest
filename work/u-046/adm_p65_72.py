import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append import append

append(admission=[
 (65, 'principle_policy', 'keep', '存量机房改造：供电系统改造（更换高效模块化UPS或HVDC设备）与制冷系统改造（优化气流组织、升级末端设备、液冷技术改造、智能控制）两类改造手段'),
 (66, 'mechanism_process', 'keep', '内蒙二期防风沙、防水、防冻专项设计优化提升：土建工艺提升与设备部署优化在防风沙、防水、防冻三个维度的具体措施'),
 (67, 'mechanism_process', 'background', '内蒙二期园区防水排涝设计提升：海绵城市设计、常规雨水排放、超标雨水排放、市政防洪接入四类措施；属项目专项设计，具体数值为项目参数，作背景材料'),
 (68, 'fact_metric', 'background', '内蒙二期绿色节能设计优化提升：年均PUE设计值1.18、WUE设计值0.55、碳抵消比例100%、清洁能源消费占比≥90%等具体项目指标与建筑评价等级；属项目指标，作背景材料'),
 (69, 'toc', 'reject', '章节过渡页（网络建设：网络技术基础、中国银行网络环境）', 'COVER_TOC'),
 (70, 'concept_definition', 'keep', '计算机网络基础概念：计算机网络定义（互联的、自治的计算机集合）、自治/互联/通信链路的含义、网络协议（约定规则、协议三要素：语法、语义、时序）与常见网络设备（路由器、交换机、防火墙）'),
 (71, 'taxonomy_framework', 'keep', '计算机网络体系结构：OSI模型（ISO 748标准、1984年发布、七层模型）各层名称与自下而上各层职责（物理层、数据链路层、网络层、传输层、会话层、表示层、应用层）'),
 (72, 'taxonomy_framework', 'keep', 'TCP/IP参考模型：与OSI模型的对应关系（应用层/传输层/网络层/数据链路层/物理层）、各层常见协议（HTTP/FTP/DNS、TCP/UDP、IP/ICMP/IGMP、PPP/PPPoE/Ethernet）与协议作用'),
])
print('admission lines:', sum(1 for _ in open('admission/u-046.jsonl', encoding='utf-8')))
