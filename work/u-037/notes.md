# u-037 初级/32-新增-基础设施运维管理-第4部分-网络基础设施及关键技术课程（109 页）判定笔记

来源：`work/u-037/grids/grid01..28.jpg`（2×2，109 页逐页视觉复核）与关键页 `work/u-037/pages/pNNN.jpg` 单页复核。

| 页 | page_class | 处置 | 说明 |
| --- | --- | --- | --- |
| 1 | cover | reject | 封面页（reject_reason: COVER_TOC） |
| 2 | toc | reject | 目录页（六章）（reject_reason: COVER_TOC） |
| 3 | transition | reject | 第一章过渡页：网络基础设施初步认识（reject_reason: COVER_TOC） |
| 4 | concept_definition | keep | 网络定义与五项网络建设目标：有效、速度、可扩展、可靠性、可管理 |
| 5 | taxonomy_framework | keep | 数据中心网络定义与业务功能分区：互联网/园区网/广域网接入区、生产/测试环境区 |
| 6 | comparison | keep | 数据中心网络架构演进三阶段：DCN1.0 STP+VRRP、DCN2.0 堆叠/M-LAG、DCN3.0 Spine-Leaf+VXLAN+EVPN |
| 7 | concept_definition | keep | 数据中心网络基础设施四类设备定义：交换机、路由器、防火墙、DNS |
| 8 | transition | reject | 第二章过渡页：交换机及关键技术介绍（reject_reason: COVER_TOC） |
| 9 | mechanism_process | keep | 交换机工作方式：基于主机原始IP/MAC地址完成数据转发的流程与路由/ MAC表 |
| 10 | concept_definition | keep | MAC地址定义、全球唯一性与IEEE 802标准 |
| 11 | concept_definition | keep | MAC地址表示：48 bit/6 Byte、十六进制表示与进制转换示例 |
| 12 | taxonomy_framework | keep | MAC地址构成（OUI+制造商分配）与分类（单播/组播/广播） |
| 13 | concept_definition | keep | IP地址组成（网络部分/主机部分）与子网掩码 |
| 14 | comparison | keep | IPv4与IPv6对比：地址长度、地址分类与特点 |
| 15 | comparison | keep | IP地址与MAC地址特点对比及VLAN/广播域说明 |
| 16 | mechanism_process | keep | ARP地址解析协议定义与六步解析过程（ARP请求/响应） |
| 17 | mechanism_process | keep | 二层冗余链路引入二层环路问题（缺乏冗余单点故障 vs 冗余带来环路） |
| 18 | mechanism_process | keep | 二层环路典型问题：广播风暴、MAC地址漂移与BUM帧 |
| 19 | mechanism_process | keep | STP生成树协议消除环路原理：阻塞冗余接口、故障时打开备用链路 |
| 20 | mechanism_process | keep | STP直连链路故障恢复：备用端口经两倍Forward Delay进入转发状态 |
| 21 | mechanism_process | keep | 二层交换机工作原理：基于MAC地址转发、MAC地址表 |
| 22 | mechanism_process | keep | 二层交换机3种数据帧处理行为：泛洪、转发、丢弃 |
| 23 | mechanism_process | keep | MAC地址学习（1）：初始MAC地址表为空 |
| 24 | mechanism_process | keep | MAC地址学习（2）：ARP广播请求目的MAC为FFFF |
| 25 | mechanism_process | keep | MAC地址学习（3）：泛洪并学习源MAC建立表项，老化时间缺省300秒 |
| 26 | mechanism_process | keep | MAC地址学习（4）：其他端口主机丢弃、主机2回复 |
| 27 | mechanism_process | keep | MAC地址学习（5）：查表单播转发并学习对端源MAC |
| 28 | concept_definition | keep | 二层交换机与三层交换机区别及VLANIF三层逻辑接口 |
| 29 | mechanism_process | keep | 三层交换机转发流程（1）：跨网段判定与发往网关 |
| 30 | mechanism_process | keep | 三层交换机转发流程（2）：路由模块查路由表匹配直连路由 |
| 31 | mechanism_process | keep | 三层交换机转发流程（3）：ARP解析目的MAC并重新封装转发 |
| 32 | concept_definition | keep | VRRP定义、VRRP网关与VRID |
| 33 | concept_definition | keep | VRRP虚拟网关、虚拟IP地址与虚拟MAC地址（0000-5e00-01xx） |
| 34 | concept_definition | keep | VRRP Master/Backup网关职责与Priority优先级选举 |
| 35 | mechanism_process | keep | VRRP典型应用：多虚拟路由器实现负载分担 |
| 36 | concept_definition | keep | 以太网链路聚合Eth-Trunk定义与作用 |
| 37 | mechanism_process | keep | LACP模式与LACPDU交互报文内容 |
| 38 | mechanism_process | keep | LACP系统优先级与主动端选举规则 |
| 39 | taxonomy_framework | keep | 交换机虚拟化堆叠三种角色（Master/Standby/Slave）与堆叠优先级 |
| 40 | mechanism_process | keep | 堆叠系统组建四步过程 |
| 41 | concept_definition | keep | M-LAG定义与跨设备链路聚合作用 |
| 42 | mechanism_process | keep | M-LAG建立过程：DFS配对、协商主备、成员口协商、双主检测、信息同步 |
| 43 | mechanism_process | keep | M-LAG故障场景转发机制：上行链路故障 |
| 44 | mechanism_process | keep | M-LAG故障场景转发机制：成员口链路故障 |
| 45 | mechanism_process | keep | M-LAG故障场景转发机制：peer-link链路故障 |
| 46 | mechanism_process | keep | M-LAG故障场景转发机制：设备故障 |
| 47 | comparison | keep | M-LAG与堆叠架构及五维度对比与选型结论 |
| 48 | mixed | keep | 框式交换机模块化设计、分布式架构、冗余备份机制与热插拔支持 |
| 49 | mixed | keep | 框式交换机电源侧/端口侧模块化、冗余与热插拔说明（硬件照片仅作辅助证据） |
| 50 | taxonomy_framework | keep | 交换机高可用部署架构：核心/汇聚/接入/服务器各层角色与部署技术 |
| 51 | transition | reject | 第三章过渡页：云网络及关键技术介绍（reject_reason: COVER_TOC） |
| 52 | principle_policy | keep | 云中心网络面临挑战：服务器规模增长、资源灵活调度、资源池范围扩大 |
| 53 | comparison | keep | 数据中心网络发展趋势：服务器规模/SDN/路由/物理架构等代际变化 |
| 54 | comparison | keep | 数据中心网络架构模型DCN1.0/2.0/3.0特征对比 |
| 55 | principle_policy | keep | 传统VLAN+STP二层网络方案局限（不支持ECMP、收敛慢、规模小） |
| 56 | mechanism_process | keep | 传统网络方案问题与VXLAN三层到TOR、路由消除环路与ECMP目标 |
| 57 | concept_definition | keep | VXLAN与Overlay网络定义、封装端点NVE与VXLAN优势 |
| 58 | concept_definition | keep | VXLAN核心概念：NVE、VTEP、VNI、VRF与两次虚拟化 |
| 59 | comparison | keep | VLAN与VXLAN对比（规格/运维/转发/收敛）及VLAN向VxLAN映射 |
| 60 | concept_definition | keep | EVPN基本概念、MP-BGP控制平面与RFC 7432 |
| 61 | mechanism_process | keep | BGP-EVPN作为VXLAN控制面的三点作用与分布式网关基本特征 |
| 62 | taxonomy_framework | keep | BGP-EVPN路由类型：Type2/Type3/Type5及作用 |
| 63 | example_dump | background | 硬SDN组网应用案例：隧道建立与控制面表项同步（示例性组网内容） |
| 64 | concept_definition | keep | SDN定义（转控分离、集中控制、开放接口）与四个层次含义 |
| 65 | taxonomy_framework | keep | SDN层级设计：业务呈现/协同层、网络控制层、Fabric网络层、虚拟平台层 |
| 66 | comparison | keep | 硬SDN与软SDN方案特点 |
| 67 | comparison | keep | 硬SDN与软SDN七维度对比（可用性/性能/扩展/运维/服务化/规模/场景） |
| 68 | example_dump | background | 硬SDN组网方案示例（含具体厂商平台），示例性方案内容 |
| 69 | mixed | keep | 软SDN管控架构四类解耦设计：管理/控制、控制面/数据面、overlay/underlay、L2-L3/L4-L7 |
| 70 | example_dump | background | 软SDN逻辑架构示例（VPC/OVS/DVR/BMS/BMGW），示例性架构内容 |
| 71 | example_dump | background | 软SDN Overlay路由发布示例（云平台/控制器/主机/L3GW交互），示例性内容 |
| 72 | transition | reject | 第四章过渡页：路由器及关键技术介绍（reject_reason: COVER_TOC） |
| 73 | concept_definition | keep | 路由器设备定位：广域网骨干/数据中心互联/跨地域分支机构，网络层智能选路 |
| 74 | concept_definition | keep | 路由器基本功能（路由/分组转发/网络管理）与五项基本条件 |
| 75 | mechanism_process | keep | 路由表生成：直连路由、静态路由、动态路由与单播路由协议 |
| 76 | mechanism_process | keep | OSPF链路状态协议核心思想与建立邻居/同步LSDB/SPF计算三步骤 |
| 77 | concept_definition | keep | BGP邻居类型（EBGP/IBGP）、BGP属性与三步工作流程 |
| 78 | comparison | keep | BGP选路规则表（Origin/PrefVal/Local_Pref/AS_Path/MED等14项） |
| 79 | fact_metric | keep | 路由器常见技术指标：带宽、吞吐量、时延、抖动 |
| 80 | concept_definition | keep | 路由器关键特性：丰富功能、高可靠、扩展性、大容量 |
| 81 | principle_policy | keep | MPLS VPN定义、L3/L2接入说明与接入约束 |
| 82 | principle_policy | keep | QoS流量优先级管理、资源分配策略与协议标准支持 |
| 83 | mixed | keep | 数据中心网络架构（核心层/汇聚层）与部署角色说明；具体设备型号为示例不抽取 |
| 84 | mechanism_process | keep | DCI骨干区部署模型：P/PE/CE角色与接入层 |
| 85 | config_or_command | reject | 常用运维命令表（display/ping/tracert等命令说明）（reject_reason: ENV_CONFIG） |
| 86 | transition | reject | 第五章过渡页：防火墙及关键技术介绍（reject_reason: COVER_TOC） |
| 87 | concept_definition | keep | 防火墙设备定位：网络边界访问控制，路由器/交换机本质是转发，防火墙本质是控制 |
| 88 | concept_definition | keep | 安全区域（Trust/DMZ/Untrust）与Inbound/Outbound定义 |
| 89 | principle_policy | keep | 数据中心防火墙部署场景（划分安全区域）与双机热备架构 |
| 90 | mechanism_process | keep | 安全策略组成（条件/动作/配置文件）与动作类型 |
| 91 | concept_definition | keep | NAT Server静态目的地址转换原理与Server-Map表项 |
| 92 | mechanism_process | keep | 流转发基本概念：会话、首包与后续包处理 |
| 93 | concept_definition | keep | 双机热备定义与作用 |
| 94 | taxonomy_framework | keep | 双机工作模式（主备备份/负载分担）与设备角色（Active/Standby/Load Sharing）判定 |
| 95 | step_by_step_operation | reject | 强制主备倒换操作命令（hrp switch等）与运维操作步骤（reject_reason: OPERATION_STEPS） |
| 96 | step_by_step_operation | reject | 防火墙双活应急故障处理操作步骤（reject_reason: OPERATION_STEPS） |
| 97 | transition | reject | 第六章过渡页：DNS及关键技术介绍（reject_reason: COVER_TOC） |
| 98 | concept_definition | keep | DNS诞生背景与域名-IP映射方式，GSLB概念 |
| 99 | taxonomy_framework | keep | 我行内网DNS服务体系架构图（DMZ/内网/生产权威/Local/分行） |
| 100 | mechanism_process | keep | 我行内网DNS四类角色（GSLB权威/总行内网缓存/DMZ出口缓存/分行DNS）部署架构与应用场景 |
| 101 | mechanism_process | keep | 总行服务器及域控域名查询逻辑与缓存机制（动态30秒/静态120秒/消化70%以上请求） |
| 102 | mechanism_process | keep | 域内终端及服务器DNS解析查询逻辑（Windows AD条件转发） |
| 103 | mechanism_process | keep | 分行终端及服务器总行域名查询逻辑（分行DNS转发） |
| 104 | mechanism_process | keep | 权威智能解析调度：正常模式动态域名轮询应答（等比例轮询/健康探测） |
| 105 | mechanism_process | keep | 权威智能解析调度：节点故障模式自动隔离与负载100% |
| 106 | fact_metric | background | 我行互联网DNS服务体系现状（12台设备/IPv4-IPv6集群/1000多动态域名），现状数据易变 |
| 107 | principle_policy | keep | 互联网智能调度场景：基于源地址的Pool/Topology调度与CDN回源 |
| 108 | mechanism_process | keep | 第三方云备份兜底逃生服务：常态透传解析与本地故障缓存代答 |
| 109 | transition | reject | 感谢观看页（reject_reason: COVER_TOC） |

## 统计

- 页判定：共 109 页；keep 92、background 5、reject 12、review 0。
- reject 枚举分布：COVER_TOC 9（封面/目录/过渡/致谢）、ENV_CONFIG 1（常用运维命令表）、OPERATION_STEPS 2（强制主备倒换、双活应急操作）。
- background 页：63, 68, 70, 71, 106（硬SDN应用/方案示例、软SDN逻辑架构与Overlay路由示例、互联网DNS现状数据）。
- page_class 分布：mechanism_process 39, concept_definition 24, comparison 10, taxonomy_framework 8, transition 7, principle_policy 6, mixed 4, example_dump 4, fact_metric 2, step_by_step_operation 2, cover 1, toc 1, config_or_command 1。
- 知识点：73 条（kb-u-037-001..073），其中 keep+objective 68 条、background 5 条；verified 全部为 false。
- 题目：50 道（q-u-037-001..050），题型 single 31、multi 11、judge 8；单知识点最多 1 题，未超过 50 题上限。
- 自查：题号/知识点编号连续；题目选项格式与答案合法；题目仅关联 keep+objective 知识点；source_pages 不含 reject 页；`python3 scripts/validate.py --unit u-037` 全绿。

## 知识点清单

| 知识点 | 标题 | disposition | examability | source_pages |
| --- | --- | --- | --- | --- |
| kb-u-037-001 | 网络定义与网络建设目标 | keep | objective | [4] |
| kb-u-037-002 | 数据中心网络定义与业务功能分区 | keep | objective | [5] |
| kb-u-037-003 | 数据中心网络架构演进三阶段 | keep | objective | [6] |
| kb-u-037-004 | 数据中心网络基础设施四类设备 | keep | objective | [7] |
| kb-u-037-005 | 交换机数据转发流程 | keep | objective | [9] |
| kb-u-037-006 | MAC地址定义、唯一性与标准 | keep | objective | [10] |
| kb-u-037-007 | MAC地址表示、构成与分类 | keep | objective | [11, 12] |
| kb-u-037-008 | IP地址组成与子网掩码 | keep | objective | [13] |
| kb-u-037-009 | IPv4与IPv6对比 | keep | objective | [14] |
| kb-u-037-010 | IP地址与MAC地址特点对比 | keep | objective | [15] |
| kb-u-037-011 | ARP地址解析协议与工作过程 | keep | objective | [16] |
| kb-u-037-012 | 二层环路问题与BUM帧 | keep | objective | [17, 18] |
| kb-u-037-013 | 生成树协议STP原理与故障恢复 | keep | objective | [19, 20] |
| kb-u-037-014 | 二层交换机工作原理与MAC地址表 | keep | objective | [21] |
| kb-u-037-015 | 二层交换机三种数据帧处理行为 | keep | objective | [22] |
| kb-u-037-016 | 交换机MAC地址学习过程 | keep | objective | [23, 24, 25, 26, 27] |
| kb-u-037-017 | 二层交换机与三层交换机及VLANIF接口 | keep | objective | [28] |
| kb-u-037-018 | 三层交换机转发流程 | keep | objective | [29, 30, 31] |
| kb-u-037-019 | VRRP定义、虚拟网关与虚拟MAC | keep | objective | [32, 33] |
| kb-u-037-020 | VRRP主备网关职责与优先级选举 | keep | objective | [34] |
| kb-u-037-021 | VRRP负载分担 | keep | objective | [35] |
| kb-u-037-022 | 链路聚合LACP定义与协议 | keep | objective | [36, 37] |
| kb-u-037-023 | LACP系统优先级与主动端选举 | keep | objective | [38] |
| kb-u-037-024 | 交换机虚拟化堆叠角色与优先级 | keep | objective | [39] |
| kb-u-037-025 | 堆叠系统组建过程 | keep | objective | [40] |
| kb-u-037-026 | M-LAG定义与作用 | keep | objective | [41] |
| kb-u-037-027 | M-LAG建立过程 | keep | objective | [42] |
| kb-u-037-028 | M-LAG故障场景转发机制 | keep | objective | [43, 44, 45, 46] |
| kb-u-037-029 | M-LAG与堆叠的区别 | keep | objective | [47] |
| kb-u-037-030 | 框式交换机模块化设计与冗余热插拔 | keep | objective | [48, 49] |
| kb-u-037-031 | 交换机高可用部署架构 | keep | objective | [50] |
| kb-u-037-032 | 云中心网络面临挑战 | keep | objective | [52] |
| kb-u-037-033 | 数据中心网络发展趋势与三阶段架构模型 | keep | objective | [53, 54] |
| kb-u-037-034 | 传统二层网络局限与VXLAN引入目标 | keep | objective | [55, 56] |
| kb-u-037-035 | VXLAN与Overlay网络概念及优势 | keep | objective | [57] |
| kb-u-037-036 | VXLAN核心概念：NVE、VTEP、VNI与两次虚拟化 | keep | objective | [58] |
| kb-u-037-037 | VLAN与VXLAN对比 | keep | objective | [59] |
| kb-u-037-038 | EVPN基本概念与MP-BGP控制平面 | keep | objective | [60] |
| kb-u-037-039 | BGP-EVPN作为VXLAN控制面的作用 | keep | objective | [61] |
| kb-u-037-040 | BGP-EVPN路由类型 | keep | objective | [62] |
| kb-u-037-041 | 硬SDN组网应用案例 | background | background | [63] |
| kb-u-037-042 | SDN定义与四层含义 | keep | objective | [64] |
| kb-u-037-043 | SDN层级设计 | keep | objective | [65] |
| kb-u-037-044 | 硬SDN与软SDN方案特点与对比 | keep | objective | [66, 67] |
| kb-u-037-045 | 软SDN管控架构的解耦设计 | keep | objective | [69] |
| kb-u-037-046 | 软SDN组网方案示例（逻辑架构） | background | background | [70] |
| kb-u-037-047 | 硬SDN组网方案示例 | background | background | [68] |
| kb-u-037-048 | 软SDN Overlay路由发布 | background | background | [71] |
| kb-u-037-049 | 路由器设备定位 | keep | objective | [73] |
| kb-u-037-050 | 路由器基本功能与基本条件 | keep | objective | [74] |
| kb-u-037-051 | 路由表生成与路由协议分类 | keep | objective | [75] |
| kb-u-037-052 | OSPF路由协议原理与关键步骤 | keep | objective | [76] |
| kb-u-037-053 | BGP协议工作流程与属性 | keep | objective | [77] |
| kb-u-037-054 | BGP选路规则 | keep | objective | [78] |
| kb-u-037-055 | 路由器常见技术指标与关键特性 | keep | objective | [79, 80] |
| kb-u-037-056 | MPLS VPN定义与接入方式 | keep | objective | [81] |
| kb-u-037-057 | QoS流量优先级与资源分配 | keep | objective | [82] |
| kb-u-037-058 | 数据中心网络架构与部署方案 | keep | objective | [83] |
| kb-u-037-059 | DCI骨干区部署模型 | keep | objective | [84] |
| kb-u-037-060 | 防火墙设备定位与本质 | keep | objective | [87] |
| kb-u-037-061 | 安全区域与Inbound/Outbound | keep | objective | [88] |
| kb-u-037-062 | 数据中心防火墙部署场景与架构 | keep | objective | [89] |
| kb-u-037-063 | 安全策略的组成与动作 | keep | objective | [90] |
| kb-u-037-064 | NAT Server原理 | keep | objective | [91] |
| kb-u-037-065 | 流转发基本概念：会话、首包与后续包 | keep | objective | [92] |
| kb-u-037-066 | 双机热备概念与工作模式/设备角色 | keep | objective | [93, 94] |
| kb-u-037-067 | DNS与GSLB概念 | keep | objective | [98] |
| kb-u-037-068 | 我行内网DNS服务体系架构 | keep | objective | [99, 100] |
| kb-u-037-069 | 内网DNS查询逻辑（总行服务器、域内终端、分行） | keep | objective | [101, 102, 103] |
| kb-u-037-070 | 权威智能解析调度逻辑 | keep | objective | [104, 105] |
| kb-u-037-071 | 我行互联网DNS服务体系现状 | background | background | [106] |
| kb-u-037-072 | 互联网智能调度场景 | keep | objective | [107] |
| kb-u-037-073 | 第三方云备份兜底逃生服务抗毁能力原理 | keep | objective | [108] |
