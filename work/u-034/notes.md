# u-034 初级/32-新增-基础设施运维管理-第1部分-IT设备运维管理介绍-开放平台设备 91页 抽取笔记

## grid01 (P1-P4)
- P1 cover reject：开放平台设备运维管理介绍，2026年5月
- P2 toc reject：目录=一、小型机；二、存储
- P3 reject 产品规格：P780主要物理规格参数（尺寸/宽/深度/占地面积/重量表），纯硬件参数
- P4 reject 产品规格：E880主要物理规格参数表，纯硬件参数
## grid02 (P5-P8)
- P5 reject 产品规格：E880/P780环境规格参数比较（适应温度/湿度/电压/最大功耗）
- P6 reject 产品规格：P780/E880主要性能参数比较（CPU核数/主频/最大内存/硬盘/扩展I/O/线程数）
- P7 keep(mixed) 小型机硬件组件：HMC=Hardware Management Console控制台，用于日常管理（监控维护、部件更换、设备启停、CPU/内存插拔、分区配置与启停均需通过HMC）；CEC=不同机型名称不同（P780(CEC)、E880(SystemNode)），主要安装CPU/内存/同名I/O插槽位；I/O扩展柜=按机型不同（P780(5802)、E880(EMX0和5887)，5887内置磁盘槽位）；小型机通过外部网线实现HMC与小型机上FSP的互联从而建立管理链接
- P8 keep(taxonomy_framework) 小型机硬件术语：HMC=小型机硬件控制台；CEC=中央电子（CPU、内存、I/O slot）；I/O扩展柜=EMX0、5802、5887；FSP卡=小型机用于内联沟通、通过HMC实现远程管理功能；GX卡/HCA卡=P780小型机用于连接5802的内部卡与线；Cablo/AOC线=E880用于连接EMX0的内部卡与线；HBA卡=用于连接外部磁盘的PCI卡；网卡=连接外部网络的PCI卡；SFP=通过光纤连接的网卡和HBA卡上的发光模块；VIOS=用于做微虚拟化和专用I/O分区；AIX=小型机上运行的操作系统；分区=小型机用分区技术将部分计算资源和I/O资源组成独立系统；LPAR=小型机计算资源横向的内部逻辑区分；SRC=小型机的日志中的8位错误代码；Location Code=小型机部件的物理位置码；SCM=小型机的CPU
## P9-P16
- P9-P16 reject 硬件图示：IBM P780/E880 location code及主要部件介绍（CEC柜正/后视图、2处理器模块CEC柜、5802扩展柜正/后视图、5802 SAS总线线缆分配图、SAS Conduit card、E880 CEC柜/System Control Unit正视图），纯硬件部件图示不出题
- P8（术语页修正单页转述）keep 术语表（已记录，以单页版为准）：HMC=小型机控制台；CEC=小型机计算资源柜；I/O扩展柜=EMX0、5802、5887；FSP=小型机用于管理的核心部件，通过与HMC相连实现管理功能；GX卡和GX线=P780小型机用于连接5802的内部卡和线；Cable卡和AOC线=E880小型机用于连接EMX0的内部卡与线；HBA卡=用于连接外部存储的PCI卡；网卡=用于连接外部网络的PCI卡；SFP=通过光纤连接的网卡和HBA卡上的发光模块；VIOS=用于做资源虚拟化的专用分区；AIX=小型机上运行的商业操作系统；分区=小型机利用分区技术将部分计算资源和I/O资源组成的一个个独立的系统；SMP绕线=小型机用于管理的核心部件之间的内部连线；SRC=小型机的日志中的8位错误代码；Location Code=小型机部件的位置码，通过他可以找到部件的物理位置；SCM=小型机的CPU
## P17-P24
- P17-P22 reject 硬件图示：E880 location code部件图（CEC柜后视图/俯视图/侧视图、EMX0扩展柜正/后视图），纯硬件图示
- P23-P24 待定：IBM HMC管理模式介绍（BOC HMC当前管理模式：所有P780均为二层面模式；P780拓扑图示，HMC1/HMC2双HMC经Hub管理两台P780_DG），网段172.16.x——管理模式概念薄，待后续页确认是否有制度性内容
## P25-P32
- P25 reject HMC连接图示：二管一模式下HMC及服务器连接端口详细图示（P780 DRAWER#1/#2 FSP连接），纯拓扑图
- P26 reject 日常操作-HMC web访问：HMC登录界面操作（用户名hdview用于巡检、Classic模式切换），操作细节
- P27-P31 reject HMC服务日志收集操作：登录HMC→Service Management→Manage Serviceable Events→选报错点Selected→View Details→查看设备序列号/分区名称/事件详细信息（F R U码、部件Location code），全程系统截图操作
- P32 keep(mixed) 故障处理原则：小型机的故障处理需参考维保策略判断，确定是否在线维护或停机维护（附故障处理参考策略表截图与维修策略文档引用），其余为截图
## P33-P40
- P33 reject 在线处理故障-I/O资源类：I/O资源在线维护操作案例（两颗硬盘更换，diag→Task Selection→RAID Array Manager→Diagnostics…命令行实操），实操细节不出题
- P34 keep 故障诊断-780/E880常见故障：780服务器最常见的故障包括电源故障、风扇故障、VRM模块故障、I/O背板故障；错误代码对照=CES电源故障:110015I1(x=1,2,3,4)、风扇故障:110076xd(x=1,2,3,4,5)、VRM故障:11002700、B1X3XE500=CEC柜子硬件故障（通常是内存/CPU）
- P35 keep(mixed，并入P34知识点) 故障代码对照表：当HMC报错误为非常见报错代码时，可通过故障代码(SRC)查询相关故障代码对照表进行故障诊断；复杂故障需结合IBM内部知识库及技术支持专家分析
- P36 keep 小型机基本维护介绍：小型机维护分两种=在线维护和停机维护。在线维护=大部分I/O资源及相关（如PCI卡和硬盘以及AOC线缆相关部件，在操作系统资源路径隔离后[需在AIX操作系统上操作]）；电源风扇等环境部件在冗余部件正常工作时也可在线维护（仅HMC上操作即可）。停机维护=大部分计算资源及相关部件（如CPU/内存及SMP、FSP线）需停机维护（需隔离信息/无法连接ASMI时用HMC）；微码/大版本升级也需停机维护（需HMC）
- P37-P40 reject 硬件更换实操：780电源模块更换过程（举例，BMC报错定位→HMC→Service Utilities→Manage Event Log→取报错事件diRepair→按HMC提示更换电源模块→LED检查）与780 I/O背板更换过程（停机前备份分区profile/SPOT backup、断主电源、拔PCI卡、移VPN卡/HBA卡、拔回线），具体部件更换操作不出题
## P41-P48（存储章节开始）
- P41 toc reject：小型机/存储 章节过渡（存储高亮）
- P42 keep(mixed，目录承载分类) 存储品牌五分类=H3C存储、华为存储、HDS存储、NetApp存储、EMC存储（目录页为唯一列出五厂商处，作为分类知识点来源）
- P43 reject CF22085存储机柜42U图示（Redundant PDUs(4)、机架内Black SAS Copper线缆/Blue SAS AOC线缆）
- P44 reject CF22085存储控制器图示（Front/Rear Node0-7、风扇/电池/LED指示灯/电源/I/O expander）
- P45 reject CF22085 R2控制器部件参数：高度2U、7个PCIe插槽、2个20-Core 2.4GHz、2个Gen5 ASIC芯片、448G内存、2个冗余SSD系统盘、1个集成的10GbE容灾端口，纯产品参数
- P46 reject H3C CF22085存储磁盘笼图示（12Gb SAS ports、25th slot not to be used）
- P47 reject 存储硬盘柜连线规则：Direct connect直连型/Daisy-chained链式连接及线缆规格（12Gb Mini-SAS HD铜缆2m/0.5m、12Gb Mini-SAS AOC光纤10m/25m/100m），实操连线细节不出题
- P48 keep(taxonomy_framework) H3C CF22085存储硬件组成：控制器（4控制器/8控制器）、接口卡（4*12Gb SAS、4*16Gb FC、2*100Gb iSCSI/FCoE等）、磁盘柜（2U/412寸、2U/123寸）、磁盘（3.5寸SAS/SAS/NL SAS、SSD等）、机架（H3C机架/通用机架）、管理平台——待单页复核精化
## P48-P56
- P48（单页精化）keep H3C CF22085存储硬件组成：控制器=4控制器/8控制器；接口卡=4*12Gb/s SAS、4*16Gb/s FC、2*10Gb/s iSCSI/FCoE、2*10Gb/s；磁盘柜=2U/24*2.5寸、2U/12*3.5寸；磁盘=2.5寸SSD/SAS、3.5寸SSD/NL-SAS；机架=H3C机架/通用机架；管理平台=1U管理服务器
- P49-P51 reject CF系列存储常用CLI命令（1）-（3）：createvv=创建vv、createvvset=创建vv组、createtpvv=创建精简vv、createcpg=创建CPG、createhost=创建用户、createhostset=创建用户组、createvlun=创建vlun、importvv=将创建的vlun mapping到host主机、controlport=管理控制器前端端口、checkhealth=存储健康检查；showsys=显示阵列基本信息、shownode=显示控制器状态、showsyssmgr=显示sys manager运行状态、showcage=显示机箱及磁盘信息、showpd=显示磁盘状态、showport=显示端口状态、showbattery=显示电池状态、showeventlog=显示日志、showalert=显示警告信息、showdate=显示当前日期、showversion=显示系统版本；showvv=显示VV信息、showcpg=显示CPG信息、showhost=显示主机定义信息、showlun=显示VV与主机映射状态、showspace -cpg=显示系统剩余可分配空间——CLI命令手册，实操不出题
- P52 keep H3C CF存储主要组件更换：控制器内存（需要停故障内存所在的Node）/控制器磁盘（需要停故障内存所在的Node）/控制器电池/控制器风扇/PCI卡/硬盘/SFP/电源——全部支持在线更换
- P53 toc reject：存储章节目录（华为存储高亮）
- P54 keep(mixed) Dorado 18000/18500产品形态：体系架构=Panga V6 ARM硬件平台、硬件自主可控；CPU采用海思自研鲲鹏920(Kunpeng920)；SSD自研；Active-Active双活。产品特点=华为独有的RDMA技术用于双活互联跨域的级联可复制；前后端全互换互联架构；免网关；内存BUF+数据防伪帧；多种数据防伪技术；I/O模块模块化热插拔、支持在线更换主要部件——需单页复核
- P55 keep 告警管理-级别说明：通过对存储系统的告警上报、告警通知方法和告警转发，有助于更好地管理告警和处理告警事件；四级告警=紧急/重要/警告/提示（级别、图标、定义、处理方式表）——需单页复核精化
- P56 reject Dorado 18500整机架构概览：BMC Chip HI1710（设备告警/远程调试/故障处理）、CPU Chip Kunpeng920（RAID/EC、DIF、Decrypt、Compression、Encryption）、Network Chip Hi1822、SSD Chip Hi1812e，芯片图示不出题
## P54-P64
- P54（单页精化）keep Dorado 18000/18500产品形态：体系架构=Panga V6 ARM硬件平台、硬件全自主可控；CPU采用海思自研鲲鹏920系列-Kunpeng920；4U独立机头；支持25*2.5寸硬盘框、36*PALM Nvme硬盘框；Active-Active冗余四控。产品特点=高性能（华为自研RDMA技术用于双控互联或多控级联）；高可靠性（前后端全互联共享架构、全冗余设计、内存BBU+数据保险箱、各种数据保护技术）；高扩展性（IO接口模块热插拔、支持28块共享接口卡）
- P55（单页精化）keep 告警管理-级别说明：通过对存储系统的告警上报、告警通知方法和告警转发，有助于更好地管理告警和处理告警事件。四级告警表=紧急（已/将会影响设备业务整体运行、造成用户业务中断）→需要立即处理否则系统将有严重故障；重要（暂未对业务造成严重影响或系统有潜在故障隐患）→需要尽快处理否则影响业务发展或加重系统故障；警告（较小故障、影响程度小、业务正常发展）→提醒维护人员及时查看告警详情、消除隐患、尽量避免更大故障；提示（较小故障影响小）→维护人员可根据告警了解设备当前运行状态、及时进行维护
- P57 reject 告警管理-检查告警：告警详情与修复建议界面操作截图
- P58 reject 检查指示灯-控制框前面板（Dorado 18500 V6）：前面板指示灯图示
- P59 reject 检查指示灯-点灯策略：BBU/风扇模块运行告警指示灯、电源指示灯、硬盘定位指示灯状态策略表，产品细节
- P60 reject 日志收集：DeviceManager导出系统数据（配置信息/事件/告警/调试日志、运行日志含S.M.A.R.T信息，导出HSSD日志*.tgz），操作细节
- P61 toc reject：存储目录（HDS存储高亮）
- P62 keep(taxonomy_framework) 缩略语表（HDS存储术语）：DKC=Disk Controller Box（盘机的控制机框部分）；CBX=Controller Box；MPB=Processor blades；CWS/E-SW=Crossbar Switch（VSPG1x00集成在Cache板中）；CHA(CFED)=Channel control adapter（前端卡，用于连接外部主机）；BKM=Battery Backup Module Kit（电池+FSSD）；DKA(BED)=Disk Adapter（后端卡，用于连接内部磁盘）；CHA(FED)=Channel Adapter（前端卡，用于连接外部主机）；DKU=Disk Unit（盘机的磁盘机框部分）；HDU=HardDisk Unit（磁盘框）；HDD=HardDisk Driver（磁盘）；SSW=SAS Switch；SVP=Service Processor（系统控制台，用于设备的管理）；SIM=Service Information Message（HDS存储期报警信息）；SSB=System Sense Byte（HDS存储减日志）——已用网格图精读，需单页复核确认
- P63-P64 reject 硬件图示：Scaling Block Processing/Capacity Example（VSP G1300 granular scaling）、Views of Controller Chassis (CBX)（BKMs/CPEXs/SVP/VSDs/Fans）
## P62（缩略语单页精化）keep HDS缩略语：DKC=Disk Controller Box（盘机的控制机框部分）含CBX=Controller Box、MPB(VSD)=Processor blades、CSW/ESW=Crossbar Switch（VSPG1x00集成在Cache板中）、Cache(CPEX)=Cache path control adapter、BKM=Battery Backup Module Kit（电池和SSD）、DKA(BED)=Disk Adapter（后端卡，用于连接内部磁盘）、CHA(FED)=Channel Adapter（前端卡，用于连接外部主机）；DKU=Disk Unit（盘机的磁盘机框部分）含HDU=HardDisk Unit（磁盘柜）、HDD=HardDisk Driver（磁盘）、SSW=SAS Switch；SVP=Service Processor（系统控制台，用于设备的管理）；SIM=Service Information Message（HDS存储的报警信息）；SSB=System Sense Byte（HDS存储底层日志）
## P65-P72
- P65 keep(mixed) VSPG1x00上的HDD、SSD和FMD：一个42U机柜支持384块HDD或SSD、最大支持2304块；HDU两种料架=SXB（2.5寸硬盘框，一个DKU包含8个HDU、每个HDU可安装24个磁盘）、USB（3.5寸硬盘框，一个DKU包含8个HDU、每个HDU可安装12个磁盘）；FMD=一个DKU包含8个HDU、每个HDU可安装12个FMD闪盘；FBX=一个DKU包含6个HDU、每个HDU可安装12个FMD闪盘
- P66 keep(mixed) VSPG1x00指示灯：READY=运行状态下常亮；ALARM=通常不亮，部件损坏时亮红灯；MESSAGE=通常不亮，系统有新的SIM产生时亮黄灯（不一定有部件损坏）；BS-ON=黄灯常亮；PS-ON=设备开机时常亮
- P67 keep(+P69合并) HDS常见故障分类：磁盘故障（Dynamic Sparring/Correction Copy 类：Media Error、Dynamic Sparring Start/Normal End/Abnormal End、Drive Blockcade(with redundancy)、Correction Copy Start/Normal End/Abnormal End、Pinned Data=数据在Cache中更换硬盘后恢复/数据块无法恢复需从备份找回）；板卡故障（CHA、DKA、MP）；电源故障（DKCPS、DKUPS）；其它（SEP=外部原因如复制链路中断、传输丢帧、MP使用率过高等）
- P68 reject VSP G1x00: Eases Data Center Planning（Increase floor-space efficiency/Eliminate hotspots/Flexibly scale，3M-30M IOPS 100M Options），英文宣传图示
- P69（并入P67）常见故障---磁盘故障细节展开
- P70 reject SVP---存储硬件状态查看：SVP界面Maintenance→Service status操作截图
- P71 reject 故障信息提取及反馈：DUMP高端存储在SVP中点击AutoDump收集，操作
- P72 toc reject：存储目录（NetApp存储高亮）
## P73-P80（NetApp存储章节）
- P73-P76 reject AFF A700硬件图示：AFF A700硬件、Chassis Front View（Fan modules）、Chassis Rear View（Slot1-11/Power Supply/Controller）、Controller Close-up & Motherboard（USB/eFEM/Console/Micro USB、Boot Media(nCUDA)、System DIMMs、Coin Cell Battery）
- P77 reject 图形界面存储检查主要点：NetApp OnCommand管理界面截图
- P78 reject 系统运行状态查看（CLI）：system health alert show=检查告警情况、cluster event log show -nodes * -severity ERROR,CRITICAL_EMERGENCY（正常=无告警；任何一个node没有spare disk或有failed Disk即非正常）、run -node * -command environment all=检查所有硬件（结果应无failed/error/warning字样）——CLI命令手册不出题
- P79 reject AutoSupport日志：system node autosupport history show/invoke/retval-nodes 等命令操作
- P80 reject 常用命令：network interface show/storage failover show/storage aggregate show/storage volume show/cluster ha show/storage disk show/sysconfig -r/system environment sensors show
## P81-P91（EMC存储章节）
- P81 toc reject：存储目录（EMC存储高亮）
- P82-P88 reject VMAX950F产品图示与参数：硬件架构连接图（96个最多可以增加交换机扩容到128个引擎）、控制器内部结构（Frontend I/O Modules/System Interface Module/Backend I/O Modules/Vault Modules/Data Reduction Modules/PCIe Switching）、Multi-core Emulation（HYPERMAX OS）、V-Brick system bay、Adjacent/Dispersed连接机构、950F/FX Directors参数（2x18-core 2.3GHz Broadwell CPUs、72 cores per V-Brick、512GB或1TB cache 可扩至2TB per V-Brick、2x6Gb SAS SLIC、1x Compression SLIC、3x host/RA SLIC）、Engine components图
- P89 keep(mixed) VMAX950F可更换部件：MMCS Modules、Directors、Director Boot Drives、Director Power Supplies、DIMM Cards、Fiber IO Modules、Ether IO Modules、Compression IO Modules、Flash IO Modules、SAS IO Modules、SFP Modules——注：均为在线更换
- P90 keep(mixed) VMAX950F维护工具：Unisphere for VMAX (GUI)（eManagement[guestOS on DIR]、External Unisphere server[Linux, VM]）、Solutions Enabler (CLI)、MMCS (DELL engineer)、REST API、VASA provider (VMware)
- P91 other reject：感谢聆听结束页

## 汇总：keep=17页（P7,8,32,34,35,36,42,48,52,54,55,62,65,66,67,89,90），reject=74页，准入率18.7%
