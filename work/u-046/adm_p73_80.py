import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append import append

append(admission=[
 (73, 'mechanism_process', 'keep', '网络分层与通信过程：报文分层封装过程（封装/转发/解封装）与源主机、交换机、路由器、目的主机各层处理示意'),
 (74, 'mechanism_process', 'keep', '网络层协议与IP地址之一：网络层协议不止IP协议（还包括ICMP、IPX等）、IPv4地址32bit点分十进制表示与IPv4报文头部字段（版本、头长度、服务类型、总长度、标识、标志、片偏移、生存时间、协议、首部检验和、源/目的IP地址等）'),
 (75, 'taxonomy_framework', 'keep', 'IP地址分类（公网地址A/B/C类与私网地址A/B/C三类预留区间）与无类域间路由CIDR及子网划分（网络前缀+子网掩码，子网划分示例）'),
 (76, 'comparison', 'keep', 'IPv4地址向IPv6地址转换的意义（地址空间、即插即用、可扩展性、QoS能力）与IPv6地址格式及包头格式'),
 (77, 'example_dump','background', 'IPv6+到网点：APN6应用场景（差异化网络服务、安全溯源）与同业先进案例（农业银行IPv6+OASSN内网应用部署），属案例与项目实践，作背景材料'),
 (78, 'concept_definition', 'keep', '路由协议基础：为什么需要路由（同网段二层通信、跨网段三层转发）、路由转发的含义与路由表组成（目的网络/掩码、下一跳、出接口）'),
 (79, 'taxonomy_framework', 'keep', '路由获取方式（直连路由、静态路由、动态路由）、最长匹配原则（逐位Bit-By-Bit比对）与动态路由分类（按工作区域分IGP/EGP，按工作机制及算法分链路状态/距离矢量）'),
 (80, 'taxonomy_framework', 'keep', '网络设备三平面：控制平面、数据平面（转发平面）、管理平面的功能、特点与典型协议/接口'),
])
print('admission lines:', sum(1 for _ in open('admission/u-046.jsonl', encoding='utf-8')))
