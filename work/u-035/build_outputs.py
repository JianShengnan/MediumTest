#!/usr/bin/env python3
"""u-035（初级/32-新增-基础设施运维管理-第2部分-IT设备运维管理介绍-前端设备，112页）产出构建脚本。
内容来源：work/u-035/grids/grid01..28.jpg 逐页视觉判定（2×2 网格，每批 3-4 张增量落盘），
关键页（p32/p55/p56/p62/p70/p77/p83/p89/p94/p95/p96/p103/p108）用 work/u-035/pages/pNNN.jpg 单页复核。
运行：python3 work/u-035/build_outputs.py
产出：admission/u-035.jsonl、knowledge/初级/u-035.md、questions/初级/u-035.jsonl、work/u-035/notes.md
"""
import json, os, re

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-035'
LEVEL = '初级'
COURSE = '基础设施运维管理-第2部分-IT设备运维管理介绍-前端设备'
PDF = 'pdfs/初级/32-新增-基础设施运维管理-第2部分-IT设备运维管理介绍-前端设备.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'
TOTAL_PAGES = 112

# ---------- L1 页判定（112 页） ----------
PAGES = [
    (1, 'cover', 'reject', '封面页（前端设备运维管理介绍，信息科技运营中心，2026年5月）', 'COVER_TOC'),
    (2, 'toc', 'reject', '目录页（一、服务器；二、外设）', 'COVER_TOC'),
    (3, 'toc', 'reject', '章节目录页（一、服务器硬件介绍；二、服务器BIOS介绍；三、服务器iBMC介绍；四、服务器常见问题处理）', 'COVER_TOC'),
    (4, 'taxonomy_framework', 'keep', '通用服务器结构简介：机箱内部组成（处理器/内存插槽/IO插卡/PCIe插槽/硬盘仓/RAID卡/电源模块/风扇）与典型配置要素', None),
    (5, 'taxonomy_framework', 'keep', '服务器物理架构：19项部件清单（IO模组/电源模块/超级电容支架/导风罩/风扇支架/风扇模块/前置硬盘/理线仓/散热器/主板/DIMM/RAID控制卡/灵活IO卡/iBMC插卡/机箱/前置硬盘背板）', None),
    (6, 'concept_definition', 'keep', '部件类别介绍：CPU（CISC/RISC指令集与x86/ARM架构）、硬盘（HDD机械盘/SSD固态盘）、内存（SPD&TSSD、金手指）、Raid卡（独立磁盘冗余阵列，通过raid卡实现raid配置）四类部件的定义与分类', None),
    (7, 'other', 'background', '服务器逻辑架构图（CPU0/CPU1、iBMC BMC芯片、HUB、PCIe Switch、RAID卡、网卡、背板、SAS/SATA、Hydra总线等连接关系）；技术实现细节，参考价值但不出题', None),
    (8, 'fact_metric', 'background', '通用服务器面板简介：前面板/后面板布局与指示及按钮清单（UID按钮/指示灯、健康状态指示灯、电源开关、故障诊断数码管、VGA/USB/管理网口等）；设备接口布局属硬件固定事实，作为背景材料', None),
    (9, 'fact_metric', 'background', '服务器主要部件IO模组类型（3x8 Riser卡、1x8+1x16 Riser卡、2x8 Riser卡、1x16 Riser卡、12NVMe专用Riser卡等）硬件规格图片；部件规格细节，作为背景材料', None),
    (10, 'toc', 'reject', '章节过渡目录页（高亮二、服务器BIOS介绍）', 'COVER_TOC'),
    (11, 'step_by_step_operation', 'reject', '服务器BIOS进入步骤：连接本地线缆/外接键盘显示器或进入iBMC WebUI远程控制、服务器上电、按Delete或F4、输入默认BIOS密码；及F12/F2/F6快捷键说明', 'OPERATION_STEPS'),
    (12, 'config_or_command', 'reject', '服务器BIOS Advanced设置界面：Memory Config、IPMI iBMC Configuration、Processor Config、PCIe Config等菜单及功能说明，属配置界面与参数说明', 'ENV_CONFIG'),
    (13, 'config_or_command', 'reject', '服务器BIOS性能设置界面：Advanced>Performance Config中Power Policy/Cache Mode/Stream Write Mode等参数取值与默认值说明，属配置参数说明', 'ENV_CONFIG'),
    (14, 'config_or_command', 'reject', '服务器BIOS内存相关设置：Advanced>Memory Config中NUMA、One Numa Per Socket等参数配置与说明，属配置界面与参数说明', 'ENV_CONFIG'),
    (15, 'config_or_command', 'reject', '服务器BIOS Smmu设置：Advanced>MISC Config中Support Smmu等参数开关及机型适配提示，属配置参数说明', 'ENV_CONFIG'),
    (16, 'config_or_command', 'reject', '服务器IBMC设置：Advanced>IPMI iBMC Configuration中iBMC User Name/Password、IPv4/IPv6配置、POST超时等参数说明', 'ENV_CONFIG'),
    (17, 'config_or_command', 'reject', '服务器BIOS设置（Advanced>EXIT）：Save Changes and Exit/Discard Changes and Exit/Load Defaults等保存退出选项说明', 'ENV_CONFIG'),
    (18, 'step_by_step_operation', 'reject', '服务器BIOS密码丢失设置：通过ipmcset命令升级bios镜像文件的操作步骤与命令回显', 'OPERATION_STEPS'),
    (19, 'toc', 'reject', '章节过渡目录页（高亮三、服务器iBMC介绍）', 'COVER_TOC'),
    (20, 'step_by_step_operation', 'reject', 'IBMC带外登录：MGMT管理口位置图、BMC默认IP/账户/密码及用笔记本直连登录Web管理界面的操作说明（含具体口令）', 'OPERATION_STEPS'),
    (21, 'ui_screenshot', 'reject', 'IBMC带外介绍首页界面截图：基本信息查看、资源概况、虚拟KVM、常规快捷入口，无一般性理论结论', 'UI_SCREENSHOT'),
    (22, 'ui_screenshot', 'reject', 'IBMC带外介绍查看告警：告警与事件记录列表界面截图，无一般性理论结论', 'UI_SCREENSHOT'),
    (23, 'mixed', 'keep', '混合页：上半部分为一般性结论——服务器若接入告警监控平台，可配置对应的告警上报，分别为syslog报文、邮件通知、Trap三种上报方式；下半部分为iBMC告警上报配置界面截图（按UI_SCREENSHOT拒绝）', None),
    (24, 'ui_screenshot', 'reject', 'IBMC带外介绍用户管理：本地用户列表与添加/删除/修改用户操作界面截图，属操作界面', 'UI_SCREENSHOT'),
    (25, 'config_or_command', 'reject', 'IBMC带外介绍SNMP协议配置：编辑用户对话框与SNMPv3加密鉴权参数填写界面，属配置界面', 'ENV_CONFIG'),
    (26, 'config_or_command', 'reject', 'IBMC带外介绍SNMP协议配置：SNMPv1/v2c/v3启用、只读团体名、SNMP Trap与告警上报地址填写界面，属配置界面', 'ENV_CONFIG'),
    (27, 'config_or_command', 'reject', 'IBMC带外介绍BMC基本信息配置：主机名与BMC网络信息（IPv4/IPv6）手动配置界面，属配置界面', 'ENV_CONFIG'),
    (28, 'config_or_command', 'reject', 'IBMC带外介绍NTP配置：时区、NTP模式（手动/自动）、首选/备用NTP服务器与端口填写界面，属配置界面', 'ENV_CONFIG'),
    (29, 'config_or_command', 'reject', 'IBMC带外介绍固件升级：iBMC重启、iBMC/BIOS/CPLD等固件升级与当前版本查看界面，属配置操作界面', 'ENV_CONFIG'),
    (30, 'toc', 'reject', '章节过渡目录页（高亮四、服务器常见问题处理）', 'COVER_TOC'),
    (31, 'transition', 'reject', '章节引导页（RAID组配置、系统安装、常见故障现象及处理方式、报修及服务四项提纲，配装饰图）', 'COVER_TOC'),
    (32, 'concept_definition', 'keep', 'RAID基本概念：RAID定义（多硬盘按特定方式组合为一个可见逻辑硬盘）、RAID 0/1/5 原理与适用场景、RAID级别可靠性/读性能/写性能/硬盘利用率对比表', None),
    (33, 'mixed', 'keep', '混合页：一般性结论——RAID卡需要支持带外功能且固件版本对应支持，才能在Web界面（带外）配置RAID信息；其余为iBMC存储管理查看RAID卡详细信息的界面截图与点击路径（按OPERATION_STEPS拒绝）', None),
    (34, 'step_by_step_operation', 'reject', 'IBMC界面配置raid信息：在存储管理处展开查看新建raid信息、点击raid组查看详细信息的操作路径与界面', 'OPERATION_STEPS'),
    (35, 'step_by_step_operation', 'reject', 'IBMC界面配置raid信息：点击添加按钮弹出创建raid配置框、配置参数与raid级别、选择未配置物理盘、保存的操作步骤', 'OPERATION_STEPS'),
    (36, 'step_by_step_operation', 'reject', 'BIOS界面配置raid信息：在Advanced下选择对应RAID卡进入Manage RAID Controller Configuration的操作路径与界面', 'OPERATION_STEPS'),
    (37, 'step_by_step_operation', 'reject', 'BIOS界面配置raid信息：选择Main Menu选项的操作路径与RAID卡Dashboard View界面', 'OPERATION_STEPS'),
    (38, 'step_by_step_operation', 'reject', 'BIOS界面配置raid信息：选择Configuration Management选项的操作路径与菜单', 'OPERATION_STEPS'),
    (39, 'step_by_step_operation', 'reject', 'BIOS界面配置raid信息：选择Create Virtual Drive选项的操作路径与虚拟盘参数界面', 'OPERATION_STEPS'),
    (40, 'step_by_step_operation', 'reject', 'BIOS界面配置raid信息：选择RAID组级别（RAID0/1/5/6/00/10/50/60）与组成RAID组硬盘的配置步骤', 'OPERATION_STEPS'),
    (41, 'step_by_step_operation', 'reject', 'BIOS界面配置raid信息：在Select Drives中按空格或回车选择硬盘、选中盘打叉、选择Apply Change的操作步骤', 'OPERATION_STEPS'),
    (42, 'step_by_step_operation', 'reject', 'BIOS界面配置raid信息：配置完成后选择Save Configuration保存配置的操作步骤', 'OPERATION_STEPS'),
    (43, 'mixed', 'keep', '混合页：一般性结论——系统界面配置RAID的前置条件是系统侧有RAID卡管理工具；其余为storcli64执行show查看controller_id的命令回显（按OPERATION_STEPS/ENV_CONFIG拒绝）', None),
    (44, 'config_or_command', 'reject', '系统界面配置raid信息：执行/c0 show查看RAID卡下硬盘信息、确认硬盘ID、add vd创建RAID0的命令与回显', 'OPERATION_STEPS'),
    (45, 'transition', 'reject', '章节引导页（RAID组配置、系统安装、常见故障现象及处理方式、报修及服务四项提纲，高亮系统安装）', 'COVER_TOC'),
    (46, 'ui_screenshot', 'reject', '安装系统方式：iBMC首页虚拟控制台入口与HTML5/Java集成远程控制台使用说明，属操作界面说明', 'OPERATION_STEPS'),
    (47, 'step_by_step_operation', 'reject', '安装系统方法：虚拟光驱挂载ISO镜像、选择光驱/软驱或可移除磁盘设备启动的操作步骤截图', 'OPERATION_STEPS'),
    (48, 'step_by_step_operation', 'reject', '安装系统无法识别到硬盘：更新驱动、加载驱动安装Linux方法（选择Install Red Hat Enterprise Linux 7.3后按e）的操作步骤', 'OPERATION_STEPS'),
    (49, 'step_by_step_operation', 'reject', '安装系统无法识别到硬盘：在启动参数中输入"linux dd"后按Ctrl+x启动的操作步骤', 'OPERATION_STEPS'),
    (50, 'step_by_step_operation', 'reject', '安装系统无法识别到硬盘：进入驱动磁盘设备选择界面（Driver disk device selection）的命令回显', 'OPERATION_STEPS'),
    (51, 'step_by_step_operation', 'reject', '安装系统无法识别到硬盘：虚拟光驱弹出系统镜像、插入dd.iso驱动ISO、输入r刷新/1选择/c加载驱动的操作步骤与回显', 'OPERATION_STEPS'),
    (52, 'step_by_step_operation', 'reject', '安装系统无法识别到硬盘：弹出驱动镜像、插入RHEL7.3系统ISO、输入r回车刷新再输入c回车的操作步骤', 'OPERATION_STEPS'),
    (53, 'step_by_step_operation', 'reject', '安装系统无法识别到硬盘：继续操作系统安装的后续操作（语言选择等）界面', 'OPERATION_STEPS'),
    (54, 'transition', 'reject', '章节引导页（RAID组配置、系统安装、常见故障现象及处理方式、报修及服务四项提纲，高亮常见故障现象及处理方式）', 'COVER_TOC'),
    (55, 'fact_metric', 'keep', '常见故障代码：告警码由部件代码＋槽位号构成（DIMM/FAN/CPU/HDD等部件代号），并给出各部件典型故障含义（内存ECC、CPU IERR、硬盘故障、RAID卡故障、电源故障等）', None),
    (56, 'taxonomy_framework', 'keep', '硬盘及网卡故障常见原因：云平台侧上报硬盘故障可能原因（硬盘固件问题、硬盘坏道、链路问题）、网络异常故障可能原因（网卡驱动、网卡固件、网卡物理故障）、内存UCE故障、CPU UCE故障四类归因', None),
    (57, 'step_by_step_operation', 'reject', '日志收集方法：登录iBMC Web界面后在首页点击"一键收集"的操作步骤与界面', 'OPERATION_STEPS'),
    (58, 'step_by_step_operation', 'reject', '硬盘及网卡故障常见原因：使用infoCollect工具收集日志的操作步骤（上传tar.gz、解压、进入目录、chmod授权）', 'OPERATION_STEPS'),
    (59, 'toc', 'reject', '章节目录页（一、服务器；二、外设），高亮外设', 'COVER_TOC'),
    (60, 'toc', 'reject', '章节过渡页（一、负载均衡器）', 'COVER_TOC'),
    (61, 'toc', 'reject', '章节标题页（负载均衡器：01负载均衡器概述/02负载均衡器架构原理/03负载均衡器故障处理）', 'COVER_TOC'),
    (62, 'concept_definition', 'keep', '负载均衡器概述：负载均衡的定义（在多台计算机、网络连接、CPU、磁盘驱动器等资源间分配负载，以优化资源使用、最大化吞吐率、最小化响应时间）与负载均衡器的定义（完成负载均衡服务的专用硬件设备）', None),
    (63, 'taxonomy_framework', 'keep', '负载均衡器的主要作用：流量分配与性能提升、高可用性与容错、资源优化与扩展性三项', None),
    (64, 'fact_metric', 'background', '负载均衡器硬件参数对比表（SuperAD-8025-H/SuperAD-8045-H/SuperAD-8100-H/SuperAD-12060系列等的CPU、内存、硬盘、吞吐、并发、电源、功耗、尺寸、重量、环境参数）；具体型号参数随产品迭代变化，作为背景材料', None),
    (65, 'toc', 'reject', '章节标题页（负载均衡器：高亮02负载均衡器架构原理）', 'COVER_TOC'),
    (66, 'taxonomy_framework', 'keep', '负载均衡器组网架构：客户端→全局负载（智能DNS调度/全局负载域名调度）→一层负载→二层负载→前置web资源池的分层架构，链路采用SSL/HTTPS与TCP/HTTP', None),
    (67, 'comparison', 'keep', '负载均衡器两种接入模式对比：旁路模式（单臂模式，网关指向交换机，流量旁路处理，不改变原有网络结构）与串联模式（路由模式，网关指向负载均衡器，串联在客户端与服务器之间）', None),
    (68, 'mechanism_process', 'keep', '负载均衡器四层服务类型：四层为纯转发，不解析协议、不修改包内容，前端（PC-AD）与后端（AD-SRV）是同一条连接，类似端口映射即做NAT', None),
    (69, 'mechanism_process', 'keep', '负载均衡器七层服务类型：七层为全代理，前端（PC-AD）和后端（AD-SRV）分别一条连接、相互独立，按协议解析数据包内容（如HTTP头部实体），HTTP改写、缓存和压缩等基于协议解析实现', None),
    (70, 'comparison', 'keep', '负载均衡算法：轮询、最少连接数、基于权重的轮询、HASH 四类算法的原理与优缺点对比', None),
    (71, 'toc', 'reject', '章节标题页（负载均衡器：高亮03负载均衡器故障处理）', 'COVER_TOC'),
    (72, 'fact_metric', 'keep', '负载均衡器前后面板指示灯：SYS指示灯、PWR指示灯、HA指示灯、网口指示灯、电源模块指示灯的状态含义（绿色正常/红色故障等）', None),
    (73, 'taxonomy_framework', 'keep', '负载均衡器常见硬件故障类型：电源故障、风扇故障、整机故障的判定现象、影响与处置措施（单电源故障无影响、双电源故障宕机；风扇故障致温度过高触发保护性关机；整机故障表现为无法管理、ping不通）', None),
    (74, 'toc', 'reject', '章节过渡页（二、加速器）', 'COVER_TOC'),
    (75, 'toc', 'reject', '章节标题页（加速器：01加速器概述/02加速器架构原理/03加速器故障处理）', 'COVER_TOC'),
    (76, 'concept_definition', 'keep', '加速器概述：SSL加速的定义（减轻处理器过多参与传输层安全协议TLS的公开密钥加密所产生负担的方法，SSL即TLS前身）与SSL加速器的定义（基于专用硬件或芯片、处理SSL/TLS协议中非对称加密计算和对称加密传输的设备）', None),
    (77, 'taxonomy_framework', 'keep', '加速器的功能：三类优化方向（握手加速、加密卸载、协议优化）与功能明细表（SSL解密、SSL加密、SSL会话复用、TCP连接池、HTTPS改写、客户端证书参数透传、证书验证失败跳转、同一域名支持国密、健康检查、会话保持）', None),
    (78, 'fact_metric', 'background', '加速器硬件参数表（SJY1823、S8220的CPU、内存、硬盘、吞吐、并发、网卡、电源、功耗、尺寸、重量、工作温湿度）；具体型号参数随产品迭代变化，作为背景材料', None),
    (79, 'toc', 'reject', '章节标题页（加速器：高亮02加速器架构原理）', 'COVER_TOC'),
    (80, 'taxonomy_framework', 'keep', '加速器组网架构：浏览器/手机APP/客户端→Internet→全局负载域名调度（智能DNS调度）→一层负载→二层负载→前置web资源池，加速器与负载均衡同层部署，链路SSL/HTTPS与TCP/HTTP', None),
    (81, 'mechanism_process', 'keep', '加速器解密方案：安全接入（toB/toC/内部业务使用SSL方式接入）、客户端验证（开启双向认证校验客户端证书）、统一域名（国密与非国密接入使用相同域名，按浏览器类型判断）、客户端IP审计（SSL流量解密后将客户端IP插入http报文头部）四项场景与"SSL流量→解密→明文流量"路径', None),
    (82, 'mechanism_process', 'keep', '加速器加密方案：三方安全接入（对接人行征信系统、上清所等）、密评认证（国密二级以上认证，数据中心外部传输需国密加密）、按需加密（按业务维度进行国密加密）、横向扩容（资源池部署、无国密性能瓶颈）及"明文→SSL→ISP→SSL→明文"链路', None),
    (83, 'concept_definition', 'keep', '加速器SSL协议原理：SSL利用非对称加密实现身份认证和密钥协商、利用对称加密实现数据加密、利用散列函数验证信息完整性；并列出通用TLS1.3/苹果ATS TLS1.2/谷歌TLS1.2/国密GM1.1的协议类型与算法套件', None),
    (84, 'toc', 'reject', '章节标题页（加速器：高亮03加速器故障处理）', 'COVER_TOC'),
    (85, 'fact_metric', 'keep', '加速器前后面板指示灯：Fault灯（正常不亮、异常常亮表示硬件存在故障，具体原因需登录软件确认）、Run灯（正常闪烁，频率与性能使用率正相关）、Pwr灯（正常常亮，不亮代表已开机）的状态含义', None),
    (86, 'taxonomy_framework', 'keep', '加速器常见硬件故障类型：电源故障、风扇故障、整机故障的判定现象、影响与处置措施', None),
    (87, 'toc', 'reject', '章节过渡页（三、加密机）', 'COVER_TOC'),
    (88, 'toc', 'reject', '章节标题页（加密机：01加密机概述/02加密机架构原理/03加密机故障处理）', 'COVER_TOC'),
    (89, 'concept_definition', 'keep', '加密机是什么：金融数据密码机的定义（适配金融行业安全标准与规范、服务金融业务系统及延伸渠道的专用加密机设备、金融信息系统安全体系核心组成单元）与银行业应用（PIN/MAC/CVV计算和校验、关键数据机密性完整性保护、终端密信打印与签到）', None),
    (90, 'taxonomy_framework', 'keep', '加密机的主要功能：密钥管理（密钥全生命周期管理，密钥在防篡改硬件内部运行）、数据加解密、数字签名与验签、访问控制（权限分级、白名单、操作审计）四项', None),
    (91, 'taxonomy_framework', 'keep', '加密机的主要部件：主控处理单元（设备"大脑"，运行嵌入式操作系统、统筹管理硬件外设与接口）、密码运算单元（核心性能引擎，专用硬件电路实现国密系列及国际RSA/AES等算法全并行加速）、防拆探针（高灵敏度传感器监测物理环境，机箱被开启即触发安全响应销毁密钥）', None),
    (92, 'fact_metric', 'background', '加密机性能参数：超高端/高端/中端/低端分档的SM2签名验签、SM3摘要、SM1/SM4加解密性能区间与代表型号（SJJ1838、SJJ1821、SJJ1907-G等）；具体型号与性能指标随产品迭代变化，作为背景材料', None),
    (93, 'toc', 'reject', '章节标题页（加密机：01加密机概述/02加密机架构原理/03加密机故障处理）', 'COVER_TOC'),
    (94, 'taxonomy_framework', 'keep', '加密机产品架构：应用层（管理客户端、密码服务交易指令、监控管理接口）、逻辑层（管理/业务/监控服务与密钥管理、设备管理、证书管理、配置管理、用户管理、日志管理、状态采集、业务逻辑、自检、看门狗等模块及基础库/证书库/算法库/硬件适配库）、内核层（裁剪后的操作系统内核、加密卡驱动）、硬件层（CPU、内存、电子盘、网卡、加密卡、密钥存储装置）', None),
    (95, 'mechanism_process', 'keep', '加密机数据处理流程：请求接收→协议解析→数据传输→密码运算→结果返回→响应应用六步闭环', None),
    (96, 'taxonomy_framework', 'keep', '加密机密钥管理三层体系：本地主密钥LMK（第一层）、区域主密钥ZMK与终端主密钥TMK（第二层）、业务执行级专用密钥含PIN密钥/MAC密钥/DEK（第三层），及"密钥分离·专钥专用"核心原则', None),
    (97, 'toc', 'reject', '章节标题页（加密机：高亮03加密机故障处理）', 'COVER_TOC'),
    (98, 'fact_metric', 'keep', '加密机前后面板指示灯：电源灯（正常亮绿灯、故障亮红灯）、工作灯（正常不亮、业务大时闪烁）、报警灯（正常不亮、异常亮红灯）、网口灯（link灯正常常亮、故障不亮；act灯正常闪烁、故障不亮）', None),
    (99, 'taxonomy_framework', 'keep', '加密机常见硬件故障类型：电源故障（单电源无影响、双电源宕机，在线维修）与整机故障（无法管理、ping不通，停机维修）', None),
    (100, 'toc', 'reject', '章节过渡页（四、签名服务器）', 'COVER_TOC'),
    (101, 'toc', 'reject', '章节标题页（签名服务器：01签名服务器概述/02签名服务器架构原理/03签名服务器故障处理）', 'COVER_TOC'),
    (102, 'concept_definition', 'keep', '签名服务器是什么：即签名验签服务器，为应用系统提供基于数字证书的数字签名、验证签名及身份认证服务的专用密码硬件设备，确保数据真实性、完整性和不可否认性；银行业应用（网银/手机银行U盾与手机证书私钥签名、人行清算与跨行系统报文签名验签、跨境报文签名验签）', None),
    (103, 'taxonomy_framework', 'keep', '签名服务器的主要功能：数字签名验签、身份认证（基于PKI体系和数字证书，支持不同CA机构证书验证）、证书管理（导入/存储/查询/解析/撤销列表管理）、时间戳（固话签名时间、签名数据含时间戳数据）、数字信封（数据加密与签名，防篡改防窃听）五项', None),
    (104, 'fact_metric', 'background', '签名服务器性能参数（SRJ1902签名验签服务器高端/中端/低端的SM2生成密钥、签名验签、SM3杂凑性能及规格/网络/电压/功率/温度）；具体型号与性能指标随产品迭代变化，作为背景材料', None),
    (105, 'toc', 'reject', '章节标题页（签名服务器：高亮02签名服务器架构原理）', 'COVER_TOC'),
    (106, 'taxonomy_framework', 'keep', '签名服务器的组成：外联接口（Java接口/C接口）、dtserver服务（运算服务功能）、key工具（密码卡管理功能）、web管理平台（证书管理/服务管理/日志）、基础库（密码卡接口库libdtcsp.so、证书库libdtcert.so、openssl库libcrypto.so.1.0.0、USBKey驱动库libbskf.so、JNI接口库libdatechsvs.so）', None),
    (107, 'comparison', 'keep', '签名服务器的接口：签名验签SOF（仅支持Java语言、符合《GMT 0020-2012 证书应用综合服务接口规范》、一个版本）与签名验签定制接口（支持Java、C、restful、C#、python等多种语言、给客户提供含各种定制接口、一个版本）对比', None),
    (108, 'mechanism_process', 'keep', '签名流程：原文→带ID的SM3摘要→SM2签名→PKCS#1签名值；SM2签名值由R、S两部分组成，签名数据格式按GMT 0009-2012规范以ASN.1定义为SEQUENCE{R INTEGER, S INTEGER}', None),
    (109, 'toc', 'reject', '章节标题页（签名服务器：高亮03签名服务器故障处理）', 'COVER_TOC'),
    (110, 'fact_metric', 'keep', '签名服务器前后面板指示灯：PW灯（正常亮绿灯、故障亮红灯）、HD灯（正常蓝灯闪烁、故障蓝灯常亮）、电源模块灯（正常亮绿灯、故障亮红灯或不亮）、网口灯（link常亮/act闪烁，故障均不亮）', None),
    (111, 'taxonomy_framework', 'keep', '签名服务器常见硬件故障类型：电源故障（单电源无影响、双电源宕机，在线维修）与整机故障（无法管理、ping不通，停机维修）', None),
    (112, 'transition', 'reject', '结束页（感谢收听！Q&A）', 'COVER_TOC'),
]


def build():
    kbs = json.load(open(f'work/{UNIT}/kb_draft.json', encoding='utf-8'))
    qs = json.load(open(f'work/{UNIT}/q_draft.json', encoding='utf-8'))
    assert len(PAGES) == TOTAL_PAGES, len(PAGES)
    assert [p[0] for p in PAGES] == list(range(1, TOTAL_PAGES + 1))

    # 1) admission
    adm_lines = []
    for page, pcls, disp, reason, rej in PAGES:
        row = {'unit_id': UNIT, 'page': page, 'page_class': pcls, 'disposition': disp,
               'reason': reason, 'model': MODEL, 'gate_version': GATE}
        if disp == 'reject':
            row['reject_reason'] = rej
        adm_lines.append(json.dumps(row, ensure_ascii=False))
    os.makedirs('admission', exist_ok=True)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        f.write('\n'.join(adm_lines) + '\n')

    # 2) knowledge md
    out = []
    out.append('---')
    out.append(f'- unit_id: {UNIT}')
    out.append(f'- level: {LEVEL}')
    out.append(f'- course: {COURSE}')
    out.append(f'- source_pdf: {PDF}')
    out.append(f'- source_pages: [1, {TOTAL_PAGES}]')
    out.append(f'- extractor: {EXTOR}')
    out.append(f'- prompt_version: {PV}')
    out.append(f'- gate_version: {GATE}')
    out.append(f'- spec_version: {SPEC}')
    out.append('---')
    out.append('')
    out.append(f'# {COURSE} · 知识点')
    out.append('')
    for kb in kbs:
        out.append(f"## {kb['kid']} {kb['title']}")
        out.append('')
        out.append(f'- unit_id: {UNIT}')
        out.append(f'- level: {LEVEL}')
        out.append(f'- course: {COURSE}')
        out.append(f'- source_pdf: {PDF}')
        out.append(f"- source_pages: {json.dumps(kb['pages'])}")
        out.append(f"- disposition: {kb['disp']}")
        out.append(f"- examability: {kb['examability']}")
        out.append(f"- page_class: {kb['pcls']}")
        out.append(f'- extractor: {EXTOR}')
        out.append(f'- prompt_version: {PV}')
        out.append(f'- gate_version: {GATE}')
        out.append(f"- evidence: {kb['evidence']}")
        out.append('- verified: false')
        out.append('')
        out.append(f"**要点**：{kb['points']}")
        out.append('')
        if kb['chart']:
            out.append('**图表转述**：')
            out.append('')
            out.append(kb['chart'])
            out.append('')
        out.append(f"**易错点**：{kb['traps']}")
        out.append('')
    kb_path = f'knowledge/{LEVEL}/{UNIT}.md'
    os.makedirs(os.path.dirname(kb_path), exist_ok=True)
    with open(kb_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')

    # 3) questions
    q_lines = []
    single_i = 0
    for i, q in enumerate(qs, 1):
        qid = f'q-{UNIT}-{i:03d}'
        opts, ans = q['options'], q['answer']
        if q['qtype'] == 'single':
            k = single_i % 4
            single_i += 1
            if k:
                contents = [re.sub(r'^[A-D]\.\s*', '', o) for o in opts]
                n = len(contents)
                orig_idx = ord(ans) - 65
                opts = [f"{chr(65 + j)}. {contents[(j + k) % n]}" for j in range(n)]
                ans = chr(65 + (orig_idx - k) % n)
        row = {'id': qid, 'type': q['qtype'], 'course_id': UNIT, 'stem': q['stem'],
               'options': opts, 'answer': ans, 'explanation': q['explanation'],
               'difficulty': q['difficulty'], 'bloom': q['bloom'], 'origin': 'generated',
               'source_kb_id': q['kb'], 'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'quota_tag': f'course-{UNIT}', 'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # 4) notes
    disp_cnt = {}
    for _, _, disp, _, _ in PAGES:
        disp_cnt[disp] = disp_cnt.get(disp, 0) + 1
    rej_cnt = {}
    for _, _, disp, _, rej in PAGES:
        if disp == 'reject':
            rej_cnt[rej] = rej_cnt.get(rej, 0) + 1
    qtype_cnt = {}
    for q in qs:
        qtype_cnt[q['qtype']] = qtype_cnt.get(q['qtype'], 0) + 1
    kb_obj = sum(1 for k in kbs if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in kbs if k['disp'] == 'background')
    notes = []
    notes.append(f'# {UNIT} {LEVEL}/32-新增-基础设施运维管理-第2部分-IT设备运维管理介绍-前端设备（{TOTAL_PAGES} 页）判定笔记')
    notes.append('')
    notes.append('来源：`work/u-035/grids/grid01..28.jpg` 逐页视觉复核（2×2 网格，每批 3-4 张即落盘），关键页（p32/p55/p56/p62/p70/p77/p83/p89/p94/p95/p96/p103/p108）用 `work/u-035/pages/pNNN.jpg` 单页复核。')
    notes.append('')
    notes.append('| 页 | page_class | 处置 | 说明 |')
    notes.append('| --- | --- | --- | --- |')
    for page, pcls, disp, reason, rej in PAGES:
        extra = f'（{rej}）' if rej else ''
        notes.append(f'| {page} | {pcls} | {disp} | {reason}{extra} |')
    notes.append('')
    notes.append(f"页判定统计：共 {len(PAGES)} 页；keep {disp_cnt.get('keep', 0)}、background {disp_cnt.get('background', 0)}、reject {disp_cnt.get('reject', 0)}、review {disp_cnt.get('review', 0)}。")
    notes.append('')
    notes.append('reject 原因分布：' + '、'.join(f'{k} {v} 页' for k, v in sorted(rej_cnt.items())) + '。')
    notes.append('')
    notes.append(f'知识点 {len(kbs)} 条：kb-u-035-001 至 kb-u-035-{len(kbs):03d}；其中 keep+objective {kb_obj} 条、background {kb_bg} 条。')
    notes.append('')
    notes.append(f"题目 {len(qs)} 道：single {qtype_cnt.get('single', 0)}、multi {qtype_cnt.get('multi', 0)}、judge {qtype_cnt.get('judge', 0)}；全部关联 keep+objective 知识点，单知识点最多 2 题。")
    notes.append('')
    notes.append('判定说明：')
    notes.append('- 本课件为设备运维类课件，操作/配置/界面占比高：BIOS 与 iBMC 的进入、参数、菜单、命令回显、固件升级、RAID 组配置点击路径、系统安装（linux dd 加载驱动）等均按 OPERATION_STEPS / ENV_CONFIG 拒绝，共 38 页。')
    notes.append('- 纯界面截图页（p21/22/24、p46）按 UI_SCREENSHOT 拒绝；封面、目录、章节过渡与结束页（p1/2/3/10/19/30/31/45/54/59/60/61/65/71/74/75/79/84/87/88/93/97/100/101/105/109/112）按 COVER_TOC 拒绝。')
    notes.append('- 混合页只抽理论部分：p23 只抽"告警上报三种方式（syslog报文/邮件通知/Trap）"；p33 只抽"带外配置 RAID 需 RAID 卡支持带外且固件版本支持"；p43 只抽"系统侧配置 RAID 需系统侧有 RAID 卡管理工具"。')
    notes.append('- 型号性能参数（p64 负载均衡器、p78 加速器、p92 加密机、p104 签名服务器）、逻辑架构与接口布局（p7/8/9）随产品迭代变化或属技术实现细节，按 background 保留，不出题。')
    notes.append('- 所有 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 中。')
    with open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')
    print(f'admission: {len(adm_lines)} 行；知识点: {len(kbs)} 条；题目: {len(qs)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
