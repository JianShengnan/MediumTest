#!/usr/bin/env python3
"""u-034（初级/32-新增-基础设施运维管理-第1部分-IT设备运维管理介绍-开放平台设备，91页）产出构建脚本。
内容来源：shard-01 执行轮对 91 页页图的视觉抽取（网格轮+术语/清单页单页复核）。
运维硬件型课件：大量硬件图示/产品参数/CLI命令/系统截图页按准入门槛拒收。
"""
import json, os, collections

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
PDF = 'pdfs/初级/32-新增-基础设施运维管理-第1部分-IT设备运维管理介绍-开放平台设备.pdf'
EXTOR = 'GLM-5.3-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'

# ---------- L1 页判定（91页） ----------
PAGES = [
 (1,'cover','reject','封面页：开放平台设备运维管理介绍'),
 (2,'toc','reject','目录页：小型机/存储'),
 (3,'other','reject','P780物理规格参数表（尺寸/重量等硬件参数）'),
 (4,'other','reject','E880物理规格参数表'),
 (5,'other','reject','E880/P780环境规格参数比较（温度/湿度/电压/功耗）'),
 (6,'other','reject','P780/E880性能参数比较（CPU/内存/扩展）'),
 (7,'taxonomy_framework','keep','小型机硬件组件构成（HMC/CEC/I/O扩展柜/FSP/互联方式）'),
 (8,'taxonomy_framework','keep','小型机常用术语定义表（HMC/CEC/FSP/VIOS/AIX/分区/LPAR等）'),
 (9,'other','reject','P780 location code部件图示（CEC柜正/后视图）'),
 (10,'other','reject','P780 location code部件图示（CEC柜俯视图）'),
 (11,'other','reject','P780 location code部件图示（2处理器模块CEC柜前视图）'),
 (12,'other','reject','P780 location code部件图示（5802扩展柜正视图）'),
 (13,'other','reject','P780 location code部件图示（5802扩展柜后视图）'),
 (14,'other','reject','主要部件介绍-5802 SAS总线线缆分配图'),
 (15,'other','reject','SAS Conduit card（5802内）部件图示'),
 (16,'other','reject','E880 location code部件图示（CEC柜/System Control Unit正视图）'),
 (17,'other','reject','E880 location code部件图示（CEC柜后视图）'),
 (18,'other','reject','E880 location code部件图示（CEC柜俯视图）'),
 (19,'other','reject','E880 location code部件图示（CEC柜侧视图）'),
 (20,'other','reject','E880 location code部件图示（CEC柜侧视图）'),
 (21,'other','reject','E880 location code部件图示（EMX0扩展柜正视图）'),
 (22,'other','reject','E880 location code部件图示（EMX0扩展柜后视图）'),
 (23,'other','reject','BOC HMC当前管理模式拓扑图（所有P780均为二层面模式）'),
 (24,'other','reject','P780 HMC管理模式拓扑图示'),
 (25,'other','reject','二管一模式下HMC及服务器连接端口详细图示'),
 (26,'other','reject','日常操作-HMC web访问登录操作截图'),
 (27,'other','reject','日常操作-HMC服务日志收集操作截图（Manage Serviceable Events）'),
 (28,'other','reject','日常操作-HMC服务日志收集操作截图（点击OK）'),
 (29,'other','reject','日常操作-HMC服务日志收集操作截图（View Details）'),
 (30,'other','reject','日常操作-HMC服务日志收集操作截图（设备序列号/分区名称）'),
 (31,'other','reject','日常操作-HMC服务日志收集操作截图（事件详细信息/F R U码/Location code）'),
 (32,'mixed','keep','故障处理总体原则：参考维保策略判断在线维护或停机维护，其余为截图'),
 (33,'other','reject','在线处理故障-I/O资源类硬盘更换实操（diag命令行操作）'),
 (34,'principle_policy','keep','780/E880常见故障诊断与错误代码对照'),
 (35,'principle_policy','keep','IBM故障代码(SRC)对照表查询与复杂故障处理路径'),
 (36,'principle_policy','keep','小型机基本维护：在线维护与停机维护的部件分界'),
 (37,'other','reject','780电源模块更换过程实操（定位报错/取报错事件）'),
 (38,'other','reject','780电源模块更换过程实操（电源线断开/新模块安装）'),
 (39,'other','reject','780电源模块更换过程实操（LED检查）'),
 (40,'other','reject','780 I/O背板更换过程实操（备份/断电/拔插卡与线缆）'),
 (41,'toc','reject','章节过渡页：存储'),
 (42,'mixed','keep','存储品牌五分类（H3C/华为/HDS/NetApp/EMC，目录页承载）'),
 (43,'other','reject','H3C CF22085存储机柜42U图示'),
 (44,'other','reject','CF22085存储控制器Front/Rear图示'),
 (45,'other','reject','CF22085 R2控制器部件参数（2U/7 PCIe/20-Core等纯产品参数）'),
 (46,'other','reject','H3C CF22085存储磁盘笼图示'),
 (47,'other','reject','存储硬盘柜连线规则（Direct connect/Daisy-chained线缆规格，实操细节）'),
 (48,'taxonomy_framework','keep','H3C CF22085存储硬件组成（控制器/接口卡/磁盘柜/磁盘/机架/管理平台）'),
 (49,'other','reject','CF系列存储常用CLI命令（1）：create类命令'),
 (50,'other','reject','CF系列存储常用CLI命令（2）：show类命令'),
 (51,'other','reject','CF系列存储常用CLI命令（3）：showvv/showcpg/showhost等'),
 (52,'principle_policy','keep','H3C CF存储主要组件更换：全部组件支持在线更换（清单）'),
 (53,'toc','reject','存储目录页（华为存储高亮）'),
 (54,'taxonomy_framework','keep','Dorado 18000/18500产品形态（体系架构+产品特点）'),
 (55,'principle_policy','keep','告警管理-四级告警级别说明（紧急/重要/警告/提示）'),
 (56,'other','reject','Dorado 18500整机架构概览（BMC/CPU/Network/SSD芯片图示）'),
 (57,'other','reject','告警管理-检查告警界面操作截图'),
 (58,'other','reject','检查指示灯-控制框前面板图示'),
 (59,'other','reject','检查指示灯-控制框前面板点灯策略表（产品细节）'),
 (60,'other','reject','日志收集操作说明（DeviceManager导出系统数据）'),
 (61,'toc','reject','存储目录页（HDS存储高亮）'),
 (62,'taxonomy_framework','keep','HDS存储缩略语表（DKC/DKU/SVP/SIM/SSB等）'),
 (63,'other','reject','Scaling Block Processing/Capacity Example图示'),
 (64,'other','reject','Views of Controller Chassis (CBX)硬件图示'),
 (65,'taxonomy_framework','keep','VSPG1x00上的HDD、SSD和FMD容量规格（42U机柜/HDU料架）'),
 (66,'principle_policy','keep','VSPG1x00指示灯含义（READY/ALARM/MESSAGE/BS-ON/PS-ON）'),
 (67,'taxonomy_framework','keep','HDS常见故障分类（磁盘/板卡/电源/其它）'),
 (68,'other','reject','VSP G1x00数据中心规划英文宣传图示'),
 (69,'mixed','keep','常见故障-磁盘故障细节展开（与P67合并为一个知识点）'),
 (70,'other','reject','SVP存储硬件状态查看操作截图'),
 (71,'other','reject','故障信息提取及反馈（SVP中AutoDump收集）操作'),
 (72,'toc','reject','存储目录页（NetApp存储高亮）'),
 (73,'other','reject','AFF A700硬件图示'),
 (74,'other','reject','AFF A700 Chassis Front View图示'),
 (75,'other','reject','AFF A700 Chassis Rear View图示'),
 (76,'other','reject','AFF A700 Controller主板图示'),
 (77,'other','reject','图形界面存储检查主要点（管理界面截图）'),
 (78,'other','reject','系统运行状态查看CLI命令（system health/cluster命令手册）'),
 (79,'other','reject','AutoSupport日志CLI命令'),
 (80,'other','reject','NetApp常用CLI命令（network/storage/cluster命令）'),
 (81,'toc','reject','存储目录页（EMC存储高亮）'),
 (82,'other','reject','VMAX950F硬件架构连接图'),
 (83,'other','reject','VMAX950F控制器内部结构图'),
 (84,'other','reject','VMAX950F控制器内部结构（Multi-core Emulation/HYPERMAX OS）'),
 (85,'other','reject','VMAX950F机器架构（V-Brick system bay）'),
 (86,'other','reject','VMAX950F硬件连接机构（Adjacent/Dispersed）'),
 (87,'other','reject','950F/FX Directors产品参数'),
 (88,'other','reject','Engine components硬件图示'),
 (89,'mixed','keep','VMAX950F可更换部件清单（注：均为在线更换）'),
 (90,'taxonomy_framework','keep','VMAX950F维护工具清单（Unisphere/Solutions Enabler/MMCS/REST API/VASA）'),
 (91,'other','reject','致谢结束页'),
]

# ---------- 知识点（16条） ----------
def K(kid, title, pages, pcls, points, chart, traps):
    return (kid, title, pages, pcls, points, chart, traps)

KBS = [
K('kb-u-034-001','小型机硬件组件构成',[7],'taxonomy_framework',
 '小型机硬件组件：HMC（Hardware Management Console）控制台，用于小型机日常管理，例如监控维护、部件更换、设备启停，CPU/内存插拔、分区配置与启停均需通过HMC完成。CEC：不同机型名称不同，P780(CEC)、E880(SystemNode)，主要安装CPU/内存、同名I/O插槽位。I/O扩展柜：按小型机类型适配的型号也不同，P780(5802)、E880(EMX0和5887)，5887设置有磁盘槽位。小型机通过外部网线实现HMC与小型机上FSP的互联从而建立管理链接。',
 '| 组件 | 说明 |\n| --- | --- |\n| HMC | 硬件管理控制台，日常管理入口 |\n| CEC | P780(CEC)/E880(SystemNode)，装CPU/内存 |\n| I/O扩展柜 | P780(5802)、E880(EMX0和5887) |\n| FSP | 通过外部网线与HMC互联建立管理链接 |',
 '机型与组件对应关系：P780用5802扩展柜、E880用EMX0和5887扩展柜。'),
K('kb-u-034-002','小型机常用术语',[8],'taxonomy_framework',
 'HMC：小型机控制台。CEC：小型机计算资源柜。I/O扩展柜：EMX0、5802、5887。FSP：小型机用于管理的核心部件，通过与HMC相连实现管理功能。GX卡和GX线：P780小型机用于连接5802的内部卡和线。Cable卡和AOC线：E880小型机用于连接EMX0的内部卡与线。HBA卡：用于连接外部存储的PCI卡。网卡：用于连接外部网络的PCI卡。SFP：通过光纤连接的网卡和HBA卡上的发光模块。VIOS：用于做资源虚拟化的专用分区。AIX：小型机上运行的商业操作系统。分区：小型机利用分区技术将部分计算资源和I/O资源组成的一个个独立的系统。SMP绕线：小型机用于管理的核心部件之间的内部连线。SRC：小型机的日志中的8位错误代码。Location Code：小型机部件的位置码，通过他可以找到部件的物理位置。SCM：小型机的CPU。',
 '| 术语 | 含义 |\n| --- | --- |\n| HMC | 小型机控制台 |\n| FSP | 与HMC相连实现管理功能的核心部件 |\n| HBA卡 | 连接外部存储的PCI卡 |\n| VIOS | 资源虚拟化专用分区 |\n| AIX | 小型机商业操作系统 |\n| SRC | 日志中的8位错误代码 |\n| SCM | 小型机的CPU |',
 '术语-含义配对高频：SCM=CPU、AIX=操作系统、SRC=8位错误代码、VIOS=虚拟化分区。'),
K('kb-u-034-003','小型机故障处理总体原则',[32],'principle_policy',
 '小型机的故障处理需参考维保策略进行判断，确定是在线维护或停机维护（行内有P780、E880维修策略文档）。日常故障信息通过HMC服务日志收集（Manage Serviceable Events），事件详细信息包含F R U码、部件Location code。',
 None,
 '"先参考维保策略判断在线/停机维护"是故障处理第一步；具体界面操作细节不出题。'),
K('kb-u-034-004','780/E880常见故障诊断与错误代码',[34,35],'principle_policy',
 '780服务器最常见的故障包括电源故障、风扇故障、VRM模块故障、I/O背板故障。错误代码参考：CES电源故障=110015I1（x=1,2,3,4）；风扇故障=110076xd（x=1,2,3,4,5）；VRM故障=11002700；B1X3XE500=CEC柜子硬件故障，通常是内存/CPU。当HMC报错误为非常见报错代码时，可以通过故障代码(SRC)查询相关的故障代码对照表进行故障诊断；对于一些复杂故障，需要结合IBM内部知识库及技术支持专家的分析进行故障诊断及维护。',
 '| 故障类型 | 错误代码 |\n| --- | --- |\n| CES电源故障 | 110015I1(x=1,2,3,4) |\n| 风扇故障 | 110076xd(x=1,2,3,4,5) |\n| VRM故障 | 11002700 |\n| CEC柜硬件故障 | B1X3XE500（通常是内存/CPU） |',
 '四大常见故障=电源/风扇/VRM模块/I/O背板；B1X3XE500对应CEC柜硬件故障（内存/CPU）。'),
K('kb-u-034-005','小型机在线维护与停机维护',[36],'principle_policy',
 '小型机维护分为两种：在线维护和停机维护。在线维护：大部分I/O资源及相关，如PCI卡和硬盘以及AOC线缆相关部件（在操作系统资源路径隔离后，需要在AIX操作系统上操作）；电源风扇等环境部件，在冗余部件正常工作的情况下也可以在线维护（仅HMC上操作即可）。停机维护：大部分计算资源及相关部件，如CPU/内存及SMP、FSP线，则需要停机维护（在需要隔离信息时，无法连接ASMI时则需要HMC）；微码/大版本升级，也需要停机维护（需HMC）。',
 '| 维护方式 | 适用部件 |\n| --- | --- |\n| 在线维护 | PCI卡、硬盘、AOC线缆；电源风扇（冗余正常时） |\n| 停机维护 | CPU/内存及SMP、FSP线；微码/大版本升级 |',
 '高频对比：I/O类资源可在线维护，计算类资源（CPU/内存/SMP/FSP线）需停机维护；AIX上操作资源路径隔离。'),
K('kb-u-034-006','存储品牌五分类',[42],'taxonomy_framework',
 '行内开放平台设备涉及的存储分为五类品牌：H3C存储、华为存储、HDS存储、NetApp存储、EMC存储。',
 None,
 '五厂商分类可出多选；注意HDS与EMC是不同厂商。'),
K('kb-u-034-007','H3C CF22085存储硬件组成',[48],'taxonomy_framework',
 'H3C CF22085存储硬件组成：控制器（4控制器、8控制器）；接口卡（4*12Gb/s SAS、4*16Gb/s FC、2*10Gb/s iSCSI/FCoE、2*10Gb/s）；磁盘柜（2U/24*2.5寸、2U/12*3.5寸）；磁盘（2.5寸SSD/SAS、3.5寸SSD/NL-SAS）；机架（H3C机架、通用机架）；管理平台（1U管理服务器）。',
 '| 组成 | 规格 |\n| --- | --- |\n| 控制器 | 4控制器/8控制器 |\n| 接口卡 | 4*12Gb/s SAS、4*16Gb/s FC等 |\n| 磁盘柜 | 2U/24*2.5寸、2U/12*3.5寸 |\n| 磁盘 | 2.5寸SSD/SAS、3.5寸SSD/NL-SAS |',
 '硬件组成六要素=控制器/接口卡/磁盘柜/磁盘/机架/管理平台。'),
K('kb-u-034-008','H3C CF存储主要组件更换',[52],'principle_policy',
 'H3C CF存储主要组件更换：控制器内存（在线更换，需要停故障内存所在的Node）、控制器磁盘（在线更换，需要停故障内存所在的Node）、控制器电池（在线更换）、控制器风扇（在线更换）、PCI卡（在线更换）、硬盘（在线更换）、SFP（在线更换）、电源（在线更换）——全部组件均支持在线更换。',
 None,
 '结论记忆点：H3C CF存储全部主要组件均可在线更换；控制器内存/磁盘更换需停故障所在的Node。'),
K('kb-u-034-009','Dorado 18000/18500产品形态',[54],'taxonomy_framework',
 '体系架构：Panga V6 ARM硬件平台，硬件全自主可控；CPU采用海思自研鲲鹏920系列-Kunpeng920；4U独立机头；支持25*2.5寸硬盘框、36*PALM Nvme硬盘框；Active-Active冗余四控。产品特点：高性能——华为自研RDMA技术用于双控互联或多控级联；高可靠性——前后端全互联共享架构、全冗余设计、内存BBU+数据保险箱、各种数据保护技术；高扩展性——IO接口模块热插拔、支持28块共享接口卡。',
 '| 特点 | 内容 |\n| --- | --- |\n| 高性能 | 华为自研RDMA技术（双控互联/多控级联） |\n| 高可靠性 | 前后端全互联共享架构、全冗余设计、内存BBU+数据保险箱 |\n| 高扩展性 | IO接口模块热插拔、支持28块共享接口卡 |',
 '三大产品特点=高性能/高可靠性/高扩展性；CPU=海思自研鲲鹏920。'),
K('kb-u-034-010','存储告警四级分类',[55],'principle_policy',
 '通过对存储系统的告警上报、告警通知方法和告警转发，有助于更好地管理告警和处理告警事件。四级告警：紧急（将警示全部或部分业务已经造成用户业务中断，或者将会发生影响的情形）——需要立即处理，否则系统将有严重故障；重要（暂未对业务造成严重影响或系统有潜在故障隐患）——需要尽快处理，否则会影响业务发展或加重系统故障；警告（较小故障、对设备有影响但影响程度小、业务正常发展）——提醒维护人员及时查看告警详情、消除隐患、尽量避免更大故障；提示（较小故障影响小）——维护人员可根据告警了解设备当前运行状态，及时进行维护。',
 '| 告警级别 | 处理方式 |\n| --- | --- |\n| 紧急 | 需要立即处理，否则系统将有严重故障 |\n| 重要 | 需要尽快处理 |\n| 警告 | 查看告警详情、消除隐患 |\n| 提示 | 了解运行状态、及时维护 |',
 '四级顺序紧急>重要>警告>提示；"需要立即处理"仅对应紧急级别。'),
K('kb-u-034-011','HDS存储缩略语',[62],'taxonomy_framework',
 'DKC=Disk Controller Box（盘机的控制机框部分），包含：CBX（Controller Box）、MPB/VSD（Processor blades）、CSW/ESW（Crossbar Switch，VSPG1x00集成在Cache板中）、Cache/CPEX（Cache path control adapter）、BKM（Battery Backup Module Kit，电池和SSD）、DKA/BED（Disk Adapter，后端卡，用于连接内部磁盘）、CHA/FED（Channel Adapter，前端卡，用于连接外部主机）。DKU=Disk Unit（盘机的磁盘机框部分），包含：HDU（HardDisk Unit，磁盘柜）、HDD（HardDisk Driver，磁盘）、SSW（SAS Switch）。SVP=Service Processor（系统控制台，用于设备的管理）。SIM=Service Information Message（HDS存储的报警信息）。SSB=System Sense Byte（HDS存储底层日志）。',
 '| 缩略语 | 含义 |\n| --- | --- |\n| DKC | 盘机的控制机框部分 |\n| DKU | 盘机的磁盘机框部分 |\n| DKA(BED) | 后端卡，连接内部磁盘 |\n| CHA(FED) | 前端卡，连接外部主机 |\n| SVP | 系统控制台，用于设备管理 |\n| SIM | HDS存储的报警信息 |\n| SSB | HDS存储底层日志 |',
 '高频配对：DKA=后端卡（内部磁盘）、CHA=前端卡（外部主机）、SIM=报警信息、SSB=底层日志。'),
K('kb-u-034-012','VSPG1x00磁盘柜容量规格',[65],'taxonomy_framework',
 '一个42U机柜支持384块HDD或SSD，最大支持2304块。HDU有两种料架：SXB——2.5寸硬盘框，一个DKU包含8个HDU，每个HDU中可安装24个磁盘；USB——3.5寸硬盘框，一个DKU包含8个HDU，每个HDU中可安装12个磁盘。FMD（闪盘）：一个DKU包含8个HDU，每个HDU中可安装12个FMD闪盘；FBX：一个DKU包含6个HDU，每个HDU中可安装12个FMD闪盘。',
 None,
 '数字考点：42U机柜384块盘、最大2304块；SXB=2.5寸（每HDU 24盘）、USB=3.5寸（每HDU 12盘）。'),
K('kb-u-034-013','VSPG1x00指示灯含义',[66],'principle_policy',
 'VSPG1x00的指示灯：READY——运行状态下常亮；ALARM——通常不亮，在有部件损坏的情况下常亮红灯；MESSAGE——通常不亮，在系统有新的SIM产生的情况下会亮黄灯，但不一定是有部件损坏；BS-ON——黄灯常亮；PS-ON——在设备开机的情况下此灯常亮。',
 '| 指示灯 | 状态 |\n| --- | --- |\n| READY | 运行状态下常亮 |\n| ALARM | 部件损坏时亮红灯 |\n| MESSAGE | 有新SIM产生时亮黄灯 |\n| PS-ON | 设备开机时常亮 |',
 'MESSAGE亮黄灯不一定代表部件损坏（仅表示有新SIM产生）是易错点。'),
K('kb-u-034-014','HDS存储常见故障分类',[67,69],'taxonomy_framework',
 'HDS存储常见故障：磁盘故障——Dynamic Sparring/Correction Copy类报错（如Media Error: Port Temporary Error、Dynamic Sparring Start/Normal End/Abnormal End、Drive Blockcade with redundancy、Correction Copy Start/Normal End/Abnormal End）；Pinned Data——数据在Cache中，更换硬盘后恢复；如Pinned Data数据块无法恢复，需要从备份找回数据。板卡故障——CHA、DKA、MP。电源故障——DKCPS、DKUPS。其它——SEP：外部原因如复制链路中断、传输丢帧、MP使用率过高等。',
 '| 故障类别 | 涉及对象 |\n| --- | --- |\n| 磁盘故障 | Dynamic Sparring/Correction Copy、Pinned Data |\n| 板卡故障 | CHA、DKA、MP |\n| 电源故障 | DKCPS、DKUPS |\n| 其它 | SEP（外部原因） |',
 '四类故障及对象代码配对：板卡=CHA/DKA/MP；电源=DKCPS/DKUPS。'),
K('kb-u-034-015','VMAX950F可更换部件',[89],'principle_policy',
 'VMAX950F可更换部件包括：MMCS Modules、Directors、Director Boot Drives、Director Power Supplies、DIMM Cards、Fiber IO Modules、Ether IO Modules、Compression IO Modules、Flash IO Modules、SAS IO Modules、SFP Modules——注：均为在线更换。',
 None,
 '核心结论：VMAX950F全部可更换部件均支持在线更换。'),
K('kb-u-034-016','VMAX950F维护工具',[90],'taxonomy_framework',
 'VMAX950F维护工具：Unisphere for VMAX（GUI），包括eManagement（guestOS on DIR）和External Unisphere server（Linux、VM）；Solutions Enabler（CLI）；MMCS（DELL engineer）；REST API；VASA provider（VMware）。',
 None,
 'GUI=Unisphere、CLI=Solutions Enabler，工具-形态配对可考。'),
]

# ---------- 题目（24题：单选10/多选8/判断6 ≈ 4:3:3） ----------
def Q(qid, qtype, stem, options, answer, expl, diff, bloom, kid, pages):
    return {'id': qid, 'type': qtype, 'stem': stem, 'options': options,
            'answer': answer, 'explanation': expl, 'difficulty': diff,
            'bloom': bloom, 'origin': 'generated', 'source_kb_id': kid,
            'source_ref': {'pdf': PDF, 'pages': pages}, 'verified': False, 'version': 1}

QS = [
Q('q-u-034-001','single','小型机日常管理（监控维护、部件更换、设备启停、分区配置与启停）通过哪个组件完成？',
  ['HMC（Hardware Management Console）','FSP','SCM','GX卡'],
  'A','HMC是硬件管理控制台，用于小型机日常管理；CPU/内存插拔、分区配置与启停均需通过HMC完成。',1,'remember','kb-u-034-001',[7]),
Q('q-u-034-002','single','小型机通过什么方式实现HMC与小型机上FSP的互联，从而建立管理链接？',
  ['外部网线','串口线','光纤直接连接','无线网络'],
  'A','小型机通过外部网线实现HMC与小型机上FSP的互联从而建立管理链接。',1,'remember','kb-u-034-001',[7]),
Q('q-u-034-003','single','小型机日志中的8位错误代码称为（）。',
  ['SRC','SCM','LPAR','SFP'],
  'A','SRC=小型机的日志中的8位错误代码；SCM=小型机的CPU；LPAR为内部逻辑区分；SFP为光模块。',1,'remember','kb-u-034-002',[8]),
Q('q-u-034-004','multi','下列小型机术语与含义对应正确的有（）。',
  ['AIX——小型机上运行的商业操作系统','VIOS——用于做资源虚拟化的专用分区','HBA卡——用于连接外部存储的PCI卡','SCM——小型机的硬盘'],
  ['A','B','C'],
  'AIX=商业操作系统、VIOS=资源虚拟化专用分区、HBA卡=连接外部存储的PCI卡均正确；SCM=小型机的CPU而非硬盘，D 错误。',2,'understand','kb-u-034-002',[8]),
Q('q-u-034-005','judge','小型机的故障处理需参考维保策略进行判断，确定是在线维护或停机维护。',
  ['正确','错误'],'正确',
  '故障处理总体原则：需参考维保策略判断是否在线维护或停机维护，再开展后续操作。',1,'remember','kb-u-034-003',[32]),
Q('q-u-034-006','single','780服务器中，错误代码11002700对应的故障类型是（）。',
  ['VRM故障','CES电源故障','风扇故障','I/O背板故障'],
  'A','错误代码对照：CES电源故障=110015I1、风扇故障=110076xd、VRM故障=11002700、B1X3XE500=CEC柜硬件故障。',2,'remember','kb-u-034-004',[34]),
Q('q-u-034-007','single','错误代码B1X3XE500表示CEC柜子硬件故障，通常涉及的部件是（）。',
  ['内存/CPU','电源','风扇','磁盘'],
  'A','B1X3XE500表示CEC柜子硬件故障，通常是内存/CPU故障。',1,'remember','kb-u-034-004',[34]),
Q('q-u-034-008','multi','780服务器最常见的故障包括（）。',
  ['电源故障','风扇故障','VRM模块故障','I/O背板故障'],
  ['A','B','C','D'],
  '780服务器最常见的故障包括电源故障、风扇故障、VRM模块故障、I/O背板故障，四项均正确。',1,'remember','kb-u-034-004',[34]),
Q('q-u-034-009','judge','当HMC报出非常见报错代码时，可以通过故障代码(SRC)查询相关的故障代码对照表进行故障诊断。',
  ['正确','错误'],'正确',
  '非常见报错代码可通过SRC查询故障代码对照表诊断；复杂故障需结合IBM内部知识库及技术支持专家的分析。',1,'remember','kb-u-034-004',[35]),
Q('q-u-034-010','single','小型机维护中，CPU/内存及SMP、FSP线等大部分计算资源相关部件需要（）。',
  ['停机维护','在线维护','仅重启即可','无需维护'],
  'A','大部分计算资源及相关部件（CPU/内存及SMP、FSP线）需要停机维护；PCI卡、硬盘、AOC线缆等I/O资源可在线维护。',1,'understand','kb-u-034-005',[36]),
Q('q-u-034-011','multi','小型机在线维护适用的部件包括（）。',
  ['PCI卡和硬盘','AOC线缆相关部件（操作系统资源路径隔离后）','电源风扇等环境部件（冗余部件正常工作时）','CPU及内存'],
  ['A','B','C'],
  '在线维护适用大部分I/O资源（PCI卡、硬盘、AOC线缆）及冗余正常时的电源风扇等环境部件；CPU/内存需停机维护。',2,'understand','kb-u-034-005',[36]),
Q('q-u-034-012','judge','小型机微码/大版本升级也需要停机维护（需HMC）。',
  ['正确','错误'],'正确',
  '微码/大版本升级需要停机维护，且需HMC操作。',1,'remember','kb-u-034-005',[36]),
Q('q-u-034-013','multi','行内开放平台设备涉及的存储品牌包括（）。',
  ['H3C存储','华为存储','HDS存储','NetApp存储','EMC存储','IBM存储'],
  ['A','B','C','D','E'],
  '存储五类品牌=H3C存储、华为存储、HDS存储、NetApp存储、EMC存储。',1,'remember','kb-u-034-006',[42]),
Q('q-u-034-014','single','H3C CF22085存储的管理平台采用（）。',
  ['1U管理服务器','2U管理服务器','4U独立机头','刀片服务器'],
  'A','H3C CF22085存储硬件组成中管理平台为1U管理服务器；4U独立机头是华为Dorado的形态。',1,'remember','kb-u-034-007',[48]),
Q('q-u-034-015','judge','H3C CF存储的控制器电池、风扇、PCI卡、硬盘、SFP、电源均支持在线更换。',
  ['正确','错误'],'正确',
  'H3C CF存储主要组件更换清单显示：控制器内存/磁盘（需停故障所在的Node）、电池、风扇、PCI卡、硬盘、SFP、电源均在线更换。',1,'remember','kb-u-034-008',[52]),
Q('q-u-034-016','single','华为Dorado 18000/18500采用的CPU是（）。',
  ['海思自研鲲鹏920系列-Kunpeng920','Intel Xeon','IBM Power','AMD EPYC'],
  'A','Dorado 18000/18500体系架构：CPU采用海思自研鲲鹏920系列-Kunpeng920，硬件全自主可控。',1,'remember','kb-u-034-009',[54]),
Q('q-u-034-017','multi','华为Dorado 18000/18500的产品特点包括（）。',
  ['高性能：华为自研RDMA技术用于双控互联或多控级联','高可靠性：前后端全互联共享架构、全冗余设计、内存BBU+数据保险箱','高扩展性：IO接口模块热插拔、支持28块共享接口卡','采用ARM架构无法自主可控'],
  ['A','B','C'],
  '三大产品特点=高性能/高可靠性/高扩展性；D错误——Dorado采用Panga V6 ARM平台且硬件全自主可控。',2,'understand','kb-u-034-009',[54]),
Q('q-u-034-018','single','存储告警级别中，"需要立即处理，否则系统将有严重故障"对应的级别是（）。',
  ['紧急','重要','警告','提示'],
  'A','紧急告警已/将会影响业务整体运行，需要立即处理否则系统将有严重故障；重要=尽快处理；警告=查看详情消除隐患；提示=了解运行状态。',1,'understand','kb-u-034-010',[55]),
Q('q-u-034-019','judge','存储告警"警告"级别的处理方式是提醒维护人员及时查看告警详情、消除隐患，尽量避免更大故障。',
  ['正确','错误'],'正确',
  '警告级别为较小故障、影响程度小，处理方式为及时查看告警详情、消除隐患、避免更大故障。',1,'remember','kb-u-034-010',[55]),
Q('q-u-034-020','single','HDS存储中，用于连接内部磁盘的后端卡是（）。',
  ['DKA(BED)','CHA(FED)','SVP','SIM'],
  'A','DKA(BED)=Disk Adapter，后端卡用于连接内部磁盘；CHA(FED)=Channel Adapter，前端卡用于连接外部主机。',2,'understand','kb-u-034-011',[62]),
Q('q-u-034-021','multi','HDS存储缩略语与含义对应正确的有（）。',
  ['DKC——盘机的控制机框部分','DKU——盘机的磁盘机框部分','SIM——HDS存储的报警信息','SSB——HDS存储的报警信息'],
  ['A','B','C'],
  'DKC=控制机框部分、DKU=磁盘机框部分、SIM=报警信息均正确；SSB=System Sense Byte为HDS存储底层日志，D 错误。',2,'understand','kb-u-034-011',[62]),
Q('q-u-034-022','single','VSPG1x00中，2.5寸硬盘框（SXB）的一个HDU中可安装的磁盘数量是（）。',
  ['24个','12个','8个','36个'],
  'A','SXB（2.5寸硬盘框）每个HDU可安装24个磁盘；USB（3.5寸）每个HDU可安装12个磁盘。',1,'remember','kb-u-034-012',[65]),
Q('q-u-034-023','judge','VSPG1x00的MESSAGE指示灯亮黄灯时，一定表示有部件损坏。',
  ['正确','错误'],'错误',
  'MESSAGE通常不亮，系统有新的SIM产生时会亮黄灯，但不一定是有部件损坏；部件损坏时ALARM常亮红灯。',2,'understand','kb-u-034-013',[66]),
Q('q-u-034-024','single','HDS存储常见故障中，板卡故障涉及的对象是（）。',
  ['CHA、DKA、MP','DKCPS、DKUPS','SEP','Pinned Data'],
  'A','板卡故障=CHA、DKA、MP；电源故障=DKCPS、DKUPS；SEP为外部原因；Pinned Data属磁盘故障。',2,'understand','kb-u-034-014',[67,69]),
Q('q-u-034-025','single','VMAX950F的维护工具中，命令行(CLI)工具是（）。',
  ['Solutions Enabler','Unisphere for VMAX','MMCS','VASA provider'],
  'A','Unisphere for VMAX为GUI工具；Solutions Enabler为CLI工具；MMCS是DELL engineer工具；VASA provider面向VMware。',1,'remember','kb-u-034-016',[90]),
Q('q-u-034-026','judge','VMAX950F的可更换部件（Directors、电源、DIMM卡、各类IO模块、SFP等）均为在线更换。',
  ['正确','错误'],'正确',
  'VMAX950F可更换部件清单注明：均为在线更换。',1,'remember','kb-u-034-015',[89]),
]

EVID = {
 'kb-u-034-001': 'HMC=Hardware Management Console控制台……均需通过HMC完成',
 'kb-u-034-002': 'HMC，小型机控制台；CEC，小型机计算资源柜；SRC，小型机的日志中的8位错误代码',
 'kb-u-034-003': '小型机的故障处理需参考维保策略进行判断，是否在线维护或停机维护',
 'kb-u-034-004': '780服务器最常见的故障包括电源故障、风扇故障、VRM模块故障、I/O背板故障',
 'kb-u-034-005': '小型机维护分为两种在线维护和停机维护',
 'kb-u-034-006': 'H3C存储/华为存储/HDS存储/NetApp存储/EMC存储',
 'kb-u-034-007': '控制器/接口卡/磁盘柜/磁盘/机架/管理平台 组成表',
 'kb-u-034-008': '控制器内存——在线更换(需要停故障内存所在的Node)……电源——在线更换',
 'kb-u-034-009': 'Panga V6 ARM硬件平台，硬件全自主可控；CPU采用海思自研鲲鹏920系列',
 'kb-u-034-010': '告警级别/图标/定义/处理方式表：紧急/重要/警告/提示',
 'kb-u-034-011': 'DKC Disk Controller Box（盘机的控制机框部分）……SVP（系统控制台）',
 'kb-u-034-012': '一个42U机柜支持384块HDD或SSD，最大支持2304块',
 'kb-u-034-013': 'READY运行状态下常亮；ALARM……亮红灯；MESSAGE……亮黄灯',
 'kb-u-034-014': '磁盘故障/板卡故障（CHA、DKA、MP）/电源故障（DKCPS、DKUPS）/其它SEP',
 'kb-u-034-015': 'MMCS Modules……SFP Modules；注：均为在线更换',
 'kb-u-034-016': 'Unisphere for VMAX (GUI)/Solutions Enabler (CLI)/MMCS (DELL engineer)',
}

# ---------- 落盘 ----------
os.makedirs(f'{ROOT}/admission', exist_ok=True)
os.makedirs(f'{ROOT}/knowledge/初级', exist_ok=True)
os.makedirs(f'{ROOT}/questions/初级', exist_ok=True)

with open(f'{ROOT}/admission/u-034.jsonl', 'w', encoding='utf-8') as f:
    for pg, pcls, disp, reason in PAGES:
        row = {'unit_id': 'u-034', 'page': pg, 'page_class': pcls,
               'disposition': disp, 'reason': reason, 'model': EXTOR,
               'gate_version': GATE}
        if disp == 'reject':
            row['reject_reason'] = reason
        f.write(json.dumps(row, ensure_ascii=False) + '\n')

md = ['---\n', '- unit_id: u-034\n', '- level: 初级\n',
      '- course: IT设备运维管理介绍-开放平台设备\n', f'- source_pdf: {PDF}\n',
      '- source_pages: [1, 91]\n', f'- extractor: {EXTOR}\n',
      f'- prompt_version: {PV}\n', f'- gate_version: {GATE}\n',
      '- spec_version: data-contract-v1.0\n', '---\n\n',
      '# IT设备运维管理介绍-开放平台设备 · 知识点\n\n']
for kid, title, pages, pcls, points, chart, traps in KBS:
    md.append(f'## {kid} {title}\n\n')
    md.append(f'- unit_id: u-034\n- level: 初级\n- course: IT设备运维管理介绍-开放平台设备\n')
    md.append(f'- source_pdf: {PDF}\n- source_pages: [{", ".join(map(str, pages))}]\n')
    md.append(f'- disposition: keep\n- examability: objective\n- page_class: {pcls}\n')
    md.append(f'- extractor: {EXTOR}\n- prompt_version: {PV}\n- gate_version: {GATE}\n')
    md.append(f'- evidence: {EVID[kid]}\n- verified: false\n\n')
    md.append(f'**要点**：{points}\n\n')
    if chart:
        md.append(f'**图表转述**：\n\n{chart}\n\n')
    md.append(f'**易错点**：{traps}\n\n')
open(f'{ROOT}/knowledge/初级/u-034.md', 'w', encoding='utf-8').write(''.join(md))

with open(f'{ROOT}/questions/初级/u-034.jsonl', 'w', encoding='utf-8') as f:
    for q in QS:
        f.write(json.dumps(q, ensure_ascii=False) + '\n')

pc = collections.Counter(d for _, _, d, _ in PAGES)
print('页判定:', len(PAGES), dict(pc), '准入率 %.1f%%' % (pc['keep'] / len(PAGES) * 100))
print('知识点:', len(KBS), '  题目:', len(QS),
      dict(collections.Counter(q['type'] for q in QS)))
