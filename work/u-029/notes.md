# u-029 初级/31-信息系统运维管理应用实践-第3部分-数据库方向（44 页）判定笔记

来源：`work/u-029/grids/grid01..11.jpg` 逐页视觉复核（2×2 网格，每批 3-4 张，判定与草稿即时落盘）。

| 页 | page_class | 处置 | 说明 |
| --- | --- | --- | --- |
| 1 | cover | reject | 封面页（49-信息系统运维管理应用实践-数据库方向，信息科技运营中心）（COVER_TOC） |
| 2 | toc | reject | 目录页（三章：数据库典型架构和发展历程/数据库部署形态/日常运维）（COVER_TOC） |
| 3 | taxonomy_framework | keep | 数据库典型架构：Shared Everything/Shared Disk/Shared Nothing 三种架构的共享资源范围、并行扩展机制与优劣对比表，含代表数据库 |
| 4 | concept_definition | keep | GaussDB数据库定义与五大特性（高可用/高性能/高弹性/高安全/易迁移）；发展时间轴与投产数据为时效性事实，不抽取 |
| 5 | concept_definition | keep | TDSQL定义（基于互联网分布式架构的金融级数据库）与1.0/2.0/3.0三代演进定位；发展时间轴与投产套数属时效性事实，不抽取 |
| 6 | toc | reject | 重复目录页（与第2页同一三章目录，仅高亮章节不同）（COVER_TOC） |
| 7 | taxonomy_framework | keep | GaussDB分布式与集中式架构对比图 + 七大组件（OM/CM/GTM/CN/DN/Storage/ETCD）职责定义与两种架构的组件构成 |
| 8 | mixed | keep | 集中式（2本地+3同城+3异地）与分布式（4本地+5同城+4异地起步）部署形态规则、数据量与TPS适用边界可抽；服务器规格（鲲鹏920、NVMe SSD等）属ENV_CONFIG不抽 |
| 9 | mechanism_process | keep | 集中式3AZ部署的高可用切换机制：DN主节点故障自动主备切换、单AZ故障主服务自动切换至另一AZ、双AZ+仲裁AZ故障需手动强起 |
| 10 | mechanism_process | keep | ECS云化存算分离集群架构：3(本地)+3(同城)+3(异地)共9节点、每集群1主2备3数据副本、同城Dorado远程复制LUN共享xlog日志 |
| 11 | taxonomy_framework | keep | GaussDB kernel三大内核引擎（SQL引擎/执行引擎/存储引擎）及各自子模块组成 |
| 12 | comparison | keep | Astrore/Ustore两种存储引擎对比表：追加更新与原地更新的原理区别、恢复复杂度、性能与稳定性 |
| 13 | concept_definition | keep | 统计信息定义（表与列数据特征元数据集合，含表级/列级统计信息）与优化器代价估算、执行计划生成的关系 |
| 14 | mechanism_process | keep | 统计信息收集两种方式（自动 Autovacuum/手动 Analyze）与全表/分区两级统计信息的触发阈值、相互独立特性 |
| 15 | concept_definition | keep | GaussDB物理备份能力定义（存储介质级集群级备份、同构库集群级恢复、全量/增量/差分并行备份、压缩/备份流控/断点续备） |
| 16 | mechanism_process | keep | 物理备份恢复的两个恢复时间点组成步骤与任意时间点恢复公式（全量+增量备份集+归档日志） |
| 17 | config_or_command | background | 管控平台TPOPS与智能运维DBMind的组件部署规格表（vCPU/内存/磁盘/部署位置/数量）及纳管能力上限，属部署配置与容量事实，参考价值但随环境版本变化 |
| 18 | mixed | keep | DRS数据复制软件的用途定位（数据迁移工具/替换OGG的实时同步工具）与使用原则可抽；组件规格表与服务器发放数量属ENV_CONFIG不抽 |
| 19 | step_by_step_operation | reject | TDSQL组件分布规划表（空白规划模板）+测试/生产环境物理机与虚拟机部署注意事项，属部署配置说明（ENV_CONFIG） |
| 20 | config_or_command | reject | TDSQL物理机规格表（P3数据库机型/P5网类型的CPU、内存、磁盘、RAID卡、网卡配置）（ENV_CONFIG） |
| 21 | fact_metric | background | TDSQL跨AZ部署拓扑（北京黑山扈/海鹰/上海周浦三地、Master与Slave1-3、上海只读集群），以机房与设备拓扑为主，参考价值但随环境变化；同城强同步结论已在第24页知识点覆盖 |
| 22 | fact_metric | background | TDSQL生产环境运维规模盘点（近2000套实例、各部署集群编号与已投产系统清单），属现状事实与时效数据 |
| 23 | mechanism_process | keep | TDSQL主从切换机制：20秒探测异常、从三个从库按log最近/网络延迟最小选主、原主降级为从、切换探测与切换过程约30秒服务不可用 |
| 24 | mechanism_process | keep | TDSQL两阶段提交机制：binlog 写盘→传输至从库转relay-log→写入磁盘ack回主库，同城两从强同步任一ack即提交完成 |
| 25 | toc | reject | 重复目录页（第三次出现同一三章目录，仅高亮章节不同）（COVER_TOC） |
| 26 | ui_screenshot | reject | GaussDB-TPOPS 平台界面截图（统一体验Console/API、实例运维、容灾管理、平台运维、日志安全菜单与实例列表），无一般性理论结论（UI_SCREENSHOT） |
| 27 | step_by_step_operation | reject | GaussDB 管理实例操作：TPOPS 平台重启、手动重启 cm_ctl stop/start 命令、gaussdbgrep 强制重启 kill -9 步骤与回显（OPERATION_STEPS） |
| 28 | step_by_step_operation | reject | GaussDB 版本升级与热补丁升级的 TPOPS 平台分步操作（版本升级、灰度升级、热补丁顺序安装、验证补丁信息命令）（OPERATION_STEPS） |
| 29 | mixed | keep | 混合页：含"行内统一备份策略"（保留天数、备份周期、备份时间段）与NAS备份需与实例主同机房的一般性原则可抽；存储设备新增与策略修改的界面操作按OPERATION_STEPS不抽 |
| 30 | step_by_step_operation | reject | GaussDB 主备切换操作：Ruby 用户切换、cm_ctl query -Cvip、cm_ctl switchover 指定AZ/指定节点命令与切换后检查（OPERATION_STEPS） |
| 31 | mechanism_process | keep | 混合页：含容灾关键指标（容灾RTO、RPO、分片日志差、日志落盘速率、待回放日志量、日志回放速率）定义与容灾倒换角色互换、倒换不解容灾关系的一般性结论；平台截图与操作不抽 |
| 32 | step_by_step_operation | reject | GaussDB 收集WDR报告与查看慢SQL：性能报告页面选择、快照生成条件说明与生成WDR报告操作（OPERATION_STEPS） |
| 33 | step_by_step_operation | reject | GaussDB 查看慢SQL：SQL诊断页面筛选操作与通过 pg_stat_activity、pg_thread_wait_status 查会话的方法（OPERATION_STEPS） |
| 34 | mixed | keep | 混合页：含"文件系统使用率接近阈值即进入只读、数据无法立即清理需调整数据库阈值"的只读保护机制可抽；chroot 沙箱、gs_guc reload 命令与具体参数值属ENV_CONFIG不抽 |
| 35 | step_by_step_operation | reject | GaussDB 参数修改的 TPOPS 平台点击路径（查找参数→筛选风险参数→修改参数值→保存生效）（OPERATION_STEPS） |
| 36 | ui_screenshot | reject | TDSQL-赤兔平台界面截图（实例详情、参数管理、数据复制方式等表单与按钮），无一般性理论结论（UI_SCREENSHOT） |
| 37 | ui_screenshot | reject | TDSQL-赤兔平台配置页截图（数据复制方式、容灾配置、备份配置等表单项），无一般性理论结论（UI_SCREENSHOT） |
| 38 | step_by_step_operation | reject | TDSQL 客户化信息配置：建库/修字符集/建用户/赋权的赤兔平台操作路径（在线DDL->创建库）与填写项（OPERATION_STEPS） |
| 39 | step_by_step_operation | reject | TDSQL 慢查询告警定位：登录赤兔->实例管理->模糊查询输入实例标识的操作步骤（OPERATION_STEPS） |
| 40 | step_by_step_operation | reject | TDSQL 慢查询排查：日志管理->慢查询按上报时间排序、按告警阈值筛选的操作步骤（OPERATION_STEPS） |
| 41 | mixed | keep | 混合页：含慢查询按执行次数/抽象SQL/平均耗时/平均扫描行数/客户端/总锁耗时六个维度的分析方法与各自瓶颈含义可抽；界面截图不抽 |
| 42 | mixed | keep | 混合页：含组件监控配置可在告警策略中查看导出、实例级(MySQL)CPU/内存/磁盘/慢查询告警开启与告警周期设置的运维原则可抽；界面截图不抽 |
| 43 | mixed | keep | 混合页：含TDSQL备份架构（备份介质NAS临时方案、长期规划对象存储、避免跨机房流量同城两机房分别挂载NAS、恢复需人工拷贝）与备份策略（默认全备开启每天全备物理备份、逻辑备份app.dump、保留15天）可抽 |
| 44 | transition | reject | 结束页（感谢收听！Q&A）（COVER_TOC） |

页判定统计：共 44 页；keep 22、background 3、reject 19、review 0。

知识点 24 条：kb-u-029-001 至 kb-u-029-024；其中 keep+objective 22 条、background 2 条。

题目 35 道：single 23、multi 5、judge 7；全部关联 keep+objective 知识点，单知识点最多 2 题。

判定说明：
- 目录重复页（p2/6/25）按 COVER_TOC 拒绝；封面 p1、结束页 p44 同为 COVER_TOC。
- 平台界面截图页（p26/36/37）按 UI_SCREENSHOT 拒绝；纯操作步骤页（p27/28/30/32/33/35/38/39/40）按 OPERATION_STEPS 拒绝；部署规格与规划页（p19/20）按 ENV_CONFIG 拒绝。
- 混合页只抽理论部分：p8（部署形态规则，服务器规格不抽）、p18（DRS 使用原则，规格表不抽）、p29（备份策略，界面操作不抽）、p31（容灾指标与倒换，截图不抽）、p34（只读阈值机制，命令与参数值不抽）、p41/42/43（分析方法与运维原则，截图不抽）。
- background：p17（TPOPS/DBMind 部署规格与纳管能力）、p21（跨 AZ 拓扑）、p22（生产运维规模盘点），有参考价值但随环境与版本变化。
- 全部 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 与题目 source_ref 中。
