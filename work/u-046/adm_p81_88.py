import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append import append

append(admission=[
 (81, 'taxonomy_framework', 'keep', '网络设备分类：框式设备（主控板MPU、交换网板SFU、线路板LPU）与盒式设备的功能分工，各板卡负责控制平面/数据平面/物理接口'),
 (82, 'comparison', 'keep', '智算网络之传统TCP/IP协议挑战（延迟大、CPU消耗高）与RDMA技术适用AI通信场景（远程直接内存访问原理、主要技术实现InfiniBand/RoCE/iWARP）'),
 (83, 'mechanism_process', 'keep', 'RoCE技术：RoCEv1（链路层协议，同一广播域任意两台主机直接访问）与RoCEv2（基于UDP/IP协议封装，可实现路由功能）的区别及报文格式'),
 (84, 'taxonomy_framework', 'keep', 'AI智算中心网络总体架构的四个平面（业务面网络、管理面网络、参数面网络、样本面网络）各自用途与网络类型要求'),
 (85, 'taxonomy_framework', 'keep', '云计算：云中心/云计算数据中心定义、云服务三层（IaaS/PaaS/SaaS）、归属分类（公有云/私有云/混合云/专有云）、Region/AZ/主机组的划分规则'),
 (86, 'taxonomy_framework', 'keep', '中国银行云网单Region逻辑架构：核心区、管理区、网络服务区、业务区、公共服务区五个逻辑分区与网络安全区域设计原则'),
 (87, 'example_dump','background', '中国银行智算云组网拓扑图（管理区、智算业务区、公共服务区、网络服务区、计算业务区及各级Leaf/Spine设备与链路带宽），属具体组网拓扑，作背景材料'),
 (88, 'toc', 'reject', '章节过渡页（网络建设：网络技术基础、中国银行网络环境）', 'COVER_TOC'),
])
print('admission lines:', sum(1 for _ in open('admission/u-046.jsonl', encoding='utf-8')))
