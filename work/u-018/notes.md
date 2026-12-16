# u-018 初级/24-数据库应用与实践（112 页）判定笔记

来源：`work/u-018/grids/grid01..28.jpg` 逐页视觉复核（2×2 网格，112 页），关键页与需细读页用 `work/u-018/pages/pNNN.jpg` 单页复核。

## 逐页判定

| 页 | page_class | 处置 | 说明 |
| --- | --- | --- | --- |
| 1 | cover | reject | 封面页（数据库应用与实践，中国银行软件中心，2026年5月）（COVER_TOC） |
| 2 | toc | reject | 目录页（第一章TDSQL基础/第二章GaussDB基础/第三章GBASE基础/第四章性能优化实战）（COVER_TOC） |
| 3 | concept_definition | keep | TDSQL产品定义：腾讯分布式数据库产品、金融级分布式架构MySQL/MariaDB内核分支、强一致高可用/全球部署架构/分布式水平扩展/高性能/企业级安全、公有云与专有云两种部署方案及三类实例形态 |
| 4 | taxonomy_framework | keep | TDSQL架构名词解释：集群/实例/SET/逻辑分片的定义与相互数量关系（SET:逻辑分片=1:N），属稳定概念框架 |
| 5 | other | background | TDSQL生产端/灾备端整体部署架构图（应用端、网络负载区、核心数据区、数据交换和备份区、管理调度区，主备与同城/异地容灾），属技术部署架构细节 |
| 6 | comparison | keep | TDSQL主备复制三种方式（异步/半同步/强同步）的语义定义、强同步机制与强同步性能结论，以及跨IDC TPS与时延对比表，属稳定比较结论 |
| 7 | principle_policy | keep | 设计规范之数据库定位：数据库仅作保证ACID的关系数据持久化存储、禁止在数据库端做运算、禁止使用未验证新功能与SQL方言扩展、OLTP禁止大事务长事务与高频大数据量聚合查询 |
| 8 | principle_policy | keep | 设计规范之应用层：联机场景禁止返回大记录集（1000条）、批量场景禁止返回过大记录集以防应用OOM；页内Java代码片段属示例，仅抽一般性原则 |
| 9 | principle_policy | keep | 数据库安全设计原则：最小分配原则的用户权限授权、数据库管理与使用权限分离、核心维护人员外不得拥有SUPER权限账号、测试演练生产环境权限设置一致、备份恢复策略、禁止简单密码与明文存密码 |
| 10 | principle_policy | keep | 数据库模型设计规范：强制使用InnoDB引擎、默认隔离级别READ-COMMITTED、事务自动提交保持开启，禁止自定义函数/存储过程/触发器/视图/外键/事件/游标、禁止存二进制大对象 |
| 11 | principle_policy | keep | 对象命名规范：只使用小写字母/数字/下划线组合、禁止拼音、索引约束命名含字段名、名字长度不超过32字符、禁止使用SQL关键字 |
| 12 | principle_policy | keep | 库设计规范：创建数据库时显式指定字符集为utf8mb4、显式设定collation、默认使用utf8mb4_bin |
| 13 | principle_policy | keep | 表设计规范：显式指定engine=innodb、统一字符集utf8mb4与utf8mb4_bin、只用RANGE/LIST/HASH基本分区方式、大表按场景分表或分区、禁止外键、活跃表大字段建议垂直分表 |
| 14 | principle_policy | keep | 字段设计规范：禁止列级自定义字符集、禁止enum/set/bit建议tinyint或smallint、整数类型按实际存储值范围选择（尤其自增列）、禁止TIMESTAMP类型（时区与2038年限制） |
| 15 | principle_policy | keep | 字段设计规范：禁止MEDIUMBLOB/LONGBLOB/MEDIUMTEXT/LONGTEXT类型、为表字段设置合适的字符存储长度 |
| 16 | principle_policy | keep | 主键设计规范：表必须有主键、禁止主键过长、确保主键唯一性与不变性、核心业务表主键禁止使用自增列 |
| 17 | principle_policy | keep | 主键设计规范续：高并发大表禁止自增列作主键（推荐分布式算法如雪花算法或中台序号发生器）、主键值禁止被更新、更换主键只能重建表并保证存量数据满足新主键唯一性约束 |
| 18 | principle_policy | keep | 索引设计规范：必须合理创建索引、频繁更新字段禁止建索引、联合索引把区分度最高字段放最前、禁止冗余索引、索引列禁止使用函数或表达式避免隐式类型转换 |
| 19 | transition | reject | 章节过渡页（第一章TDSQL基础→第二章GaussDB基础，仅章节目录导航）（COVER_TOC） |
| 20 | concept_definition | keep | GaussDB产品定义：华为自研信创企业级关系型数据库，支持SQL2003标准语法，兼容x86/ARM/鲲鹏，高吞吐强一致事务、金融级高可用、大数据高性能查询；支持集中式与分布式，分布式采用MPP+Share-Nothing架构 |
| 21 | taxonomy_framework | keep | GaussDB关键组件介绍：CM集群管理模块、GTM全局事务控制器、WLM工作负载管理器、CN、DN、ETCD分布式键值存储系统的职责定义 |
| 22 | taxonomy_framework | keep | GaussDB数据库逻辑结构（1）：Database Cluster/Database 层次与数据库对象枚举（表、索引、分区、视图、序列、存储过程、自定义函数、触发器、表空间、高级包），含行存储示意 |
| 23 | concept_definition | keep | GaussDB数据库逻辑结构（2）：Schema定义（数据库形式语言描述的结构、对象集合）与四项作用（多用户隔离、逻辑组便于管理、命名空间避免重名、包含表等对象/数据类型/函数/操作符） |
| 24 | comparison | keep | GaussDB表空间（Tablespace）与模式（Schema）五维对比：层次、管理对象、作用域、权限控制、典型用途，属稳定比较结论 |
| 25 | taxonomy_framework | keep | GaussDB逻辑结构图与对象层次：Cluster→DN→Database→Tablespace→Table→Datafile Segment→Block，各对象定义与归属约束，Block默认大小8KB |
| 26 | taxonomy_framework | keep | GaussDB数据库兼容模式（模式A/B/C/PG/ORA对应Oracle/mysql/Teradata/PostgreSQL/分布式Oracle语法）与Database使用注意事项（统一A模式、单库连接、UTF-8编码），属稳定制度事实 |
| 27 | mixed | keep | 混合页：上半为CREATE/ALTER/DROP DATABASE命令回显（操作步骤不抽取），下半Database设计常用原则（不得直接用postgres库、不删owner、必须指定UTF8编码、不用关键字命名、建议指定排序顺序）为理论规范 |
| 28 | mixed | keep | 混合页：Schema使用原因（团队隔离/权限隔离/命名空间隔离）、模式与用户弱绑定关系为理论；CREATE SCHEMA命令回显属操作示例不抽取 |
| 29 | concept_definition | keep | Public Schema 定义与生产环境禁用原因（权限滥用致恶意对象注入与数据泄露、默认search_path含public致优化器错误选择索引和表），以及search_path配置项语义（会话级变量、按schema列表顺序搜索） |
| 30 | principle_policy | keep | GaussDB特殊模式（pg_temp/pg_catalog/$user/public）的定位与默认权限，以及模式设计原则（不建PG_前缀、USAGE/CREATE权限授予、跨模式访问需加模式名） |
| 31 | comparison | keep | GaussDB存储模型：行存与列存混合存储的适用场景对比（OLTP默认行存、复杂查询大数据量OLAP推荐列存），以及行存/列存支持的分区方式差异 |
| 32 | mixed | keep | 混合页：建表/插入/更新/查看/删除命令回显属操作步骤；其中多行批量插入提升效率、批量更新删除产生删除标记需定期VACUUM FULL、全表删除建议TRUNCATE不建议DELETE 为一般性结论 |
| 33 | concept_definition | keep | GaussDB分区表定义（节点内部按策略水平分表、逻辑表称分区表/物理块称分区）、支持的分区方式、分区与索引（全局索引global与本地索引local，删除分区导致全局索引失效）与分区表四项优势 |
| 34 | taxonomy_framework | keep | 分区类型定义（Range/Interval/List/Hash）与集中式/分布式支持的分区层级差异（集中式支持一二级分区，分布式仅支持一级），含分区数上限公式 |
| 35 | taxonomy_framework | keep | 索引类型分类（唯一索引/多字段索引/部分索引/表达式索引）定义与约束，以及分区索引LOCAL/GLOBAL区别 |
| 36 | principle_policy | keep | 索引管理原则（频繁查询字段建索引、组合索引区分度最大字段居前、禁止冗余重复索引）与索引使用限制（等值/范围查询有效、最左匹配原则、隐式转换与函数致失效、覆盖索引） |
| 37 | step_by_step_operation | reject | 索引创建语句回显（普通表索引、唯一索引、多字段索引、部分索引、表达式索引、分区表索引的 CREATE INDEX 命令示例），纯操作步骤（OPERATION_STEPS） |
| 38 | fact_metric | keep | GaussDB整数类型（TINYINT/SMALLINT/INTEGER/BIGINT/INT16及UNSIGNED）存储空间与取值范围表，以及类型选择原则（INTEGER平衡、无符号类型仅sql_compatibility='B'行存引擎支持） |
| 39 | principle_policy | keep | GaussDB二进制浮点类型为不精确数值类型（内部存储为近似值）及四项使用注意事项：精确存储用numeric、复杂计算需评估、浮点数比较差异、下溢错误 |
| 40 | fact_metric | keep | GaussDB浮点与定点数值类型对照表（REAL/FLOAT4、DOUBLE PRECISION/FLOAT8、FLOAT(p)、BINARY_DOUBLE、DEC、INTEGER(p,s)）的存储空间与范围 |
| 41 | fact_metric | keep | GaussDB任意精度类型：NUMERIC/DECIMAL/NUMBER 的精度与标度取值范围、存储与范围，以及优先选择整数类型、建议指定精度p与标度s的原则 |
| 42 | fact_metric | keep | GaussDB字符类型（CHAR(n)/VARCHAR(n)/VARCHAR2(n)/NVARCHAR2(n)/TEXT/CLOB）的描述与存储空间规格，属稳定类型规格 |
| 43 | principle_policy | keep | 字符类型使用说明：元组总大小建议不超过1GB、NCHAR为bpchar别名/VARCHAR2(n)为VARCHAR(n)别名、超过1GB的clob仅dbe_lob相关高级包支持、A兼容模式下默认空字符串转null |
| 44 | fact_metric | keep | GaussDB二进制类型（BLOB/RAW/BYTEA）的描述与存储空间规格，以及元组总大小不超过1GB-1字节、RAW(n)中n仅为建议值不校验的结论 |
| 45 | fact_metric | keep | GaussDB日期/时间类型（DATE、TIME、TIMESTAMP、TIMESTAMPTZ）的描述与存储空间规格，含A兼容下DATE映射TIMESTAMP(0) |
| 46 | fact_metric | keep | GaussDB日期/时间类型（SMALLDATETIME、INTERVAL、reltime、abstime）规格与四条使用说明（自动忽略末尾零、精度p默认6、INTERVAL内部用int32/double、超范围不报错但不保证正确） |
| 47 | concept_definition | keep | UUID数据类型定义（RFC4122/ISO IEC 9834-8:2005 通用唯一标识符、算法产生的128位标识符、8-4-4-12分组共32个数字）与输入格式兼容性 |
| 48 | comparison | keep | JSON 结构定义（标量/数组/对象）与 JSON 与 JSONB 的机制差异对比（完整复制文本 vs 解析后二进制格式、效率、去重排序、索引支持）及 JSONB 三项注意事项 |
| 49 | principle_policy | keep | GaussDB对象命名规范：名称长度必须小于63个字节、禁止以pg_/gs_/adm_/my_/db_为前缀、禁止使用关键字、禁止使用双引号包裹的字符串定义对象名 |
| 50 | principle_policy | keep | GaussDB数据库设计规范：禁止使用postgres数据库必须为业务创建DATABASE、创建Database必须设置字符集编码UTF8与兼容性DBCOMPATIBILITY（集中式A/分布式ORA） |
| 51 | principle_policy | keep | GaussDB数据库设计规范：单实例自定义DATABASE建议不超过3个、强制不超过10个；禁止使用public schema必须为业务创建schema；多库部署时用Database隔离的理由与适用场景 |
| 52 | principle_policy | keep | GaussDB数据表设计规范：必须使用行存及ASTORE引擎、非自扩展分区定义上边界Maxvalue防数据溢出、维护分区时用UPDATE GLOBAL INDEX子句避免Global索引失效 |
| 53 | principle_policy | keep | GaussDB字段设计规范：定长用CHAR(n)/变长用VARCHAR(n)并指定最大长度（Oracle兼容下n含义差异），以及按字段特征优先使用的数据类型清单 |
| 54 | principle_policy | keep | GaussDB字段设计规范：必须按取值范围选择整数类型（超BIGINT范围用NUMERIC/DECIMAL）、单表大字段不超过8个、不预留字段、字符类型字段不应存储时间/日期/数字类数据 |
| 55 | principle_policy | keep | GaussDB索引/约束设计规范：合理设计组合索引避免冗余、索引字段总长不超过50字节、NULL约束规则、建立业务主键、联机事务建索引必须加CONCURRENTLY参数 |
| 56 | principle_policy | keep | GaussDB视图设计规范：不建议使用视图（行内实施策略禁止自定义函数/存储过程/触发器/视图/SEQUENCE/外键/事件）、视图内禁止嵌套、禁止排序操作、禁止SELECT以外的DML |
| 57 | principle_policy | keep | GaussDB存储过程/自定义函数设计规范：联机交易禁止使用、批量交易谨慎使用、禁止使用FENCED和NOT FENCED参数、VARCHAR/VARCHAR2输出参数个数不超过50个 |
| 58 | principle_policy | keep | GaussDB触发器/外键/序列设计规范：禁止使用触发器与外键（DRS迁移同步目标库同样禁止）、建议使用技术中台序号发生器组件 |
| 59 | transition | reject | 章节过渡页（第二章GaussDB基础→第三章GBASE基础，仅章节目录导航）（COVER_TOC） |
| 60 | concept_definition | keep | GBase 8a MPP Cluster 概念与架构：南大通用大规模分布式并行数据库集群、基于GBase 8a列存储数据库的Shared Nothing架构、高性能高可用高扩展、面向TB~PB级数据仓库/BI/决策支持系统 |
| 61 | comparison | keep | 三种数据库产品结构对比：单机数据库（计算集中/存储集中）、共享数据库Oracle RAC（计算分布/存储集中）、MPP+Shared Nothing如GBase/HBase（计算分布/存储分布） |
| 62 | taxonomy_framework | keep | GBase联邦架构定义（主节点构成独立集群、掌握元数据、元数据一致性与集群协议通信限于主节点集群、工作节点只维持工作数据、心跳维持）与无SPOF、计算层横向扩展、>300节点、>30PB 特征 |
| 63 | taxonomy_framework | keep | GBase 8a 产品结构组件职责：统一接口层（JDBC/ODBC/ADO.Net/CAPI）、GCluster（SQL解析/优化/分布式执行计划生成与调度）、GCWare（集群间共享信息与多副本一致性控制）、GNode（数据存储与计算单元） |
| 64 | taxonomy_framework | keep | GBase Coordinator Cluster（管理集群/统一入口节点集合，运行gclusterd、gcware、gcmonitor、gcadmin、gcrecover）与Data Cluster（数据存储集群，运行gbased、gcmonitor、syncClient、syncServer）的职责定义 |
| 65 | fact_metric | keep | GBase 8a MPP Cluster 各服务默认端口说明表（Gcluster 5258/TCP、Gnode 5050/TCP、Gcware 5918/TCP-UDP）及端口含义，属稳定产品规格 |
| 66 | mechanism_process | keep | GBase列存储核心技术与列存优势：逻辑模型到物理模型的映射规则、按列读取不读取无效列大幅降低IO、按列存储数据结构相似压缩比高，列存优势在查询/统计/分析 |
| 67 | mechanism_process | keep | GBase存储单元DC（DataCell）机制：连续65536行数据组成一个DC数据包为IO基本单位、最后一个DC为尾块不压缩不生成智能索引、DC文件按2G大小分裂、1个DC只能存储在一个列文件中 |
| 68 | mechanism_process | keep | GBase高效压缩机制：压缩粒度（库/表/列）、压缩算法（内置多种算法、数据类型不同算法不同）、压缩流程（预处理→算法选择→执行压缩→记录压缩信息）与三项压缩收益 |
| 69 | mechanism_process | keep | GBase数据压缩配置说明：全局压缩（配置文件gbase_compression_num_method/str_method）、表级压缩与列级压缩的配置方式，num_method与str_method取值含义（0不压缩/3深度/5轻度） |
| 70 | comparison | keep | GBase粗粒度智能索引与传统B-tree索引/Bitmap索引六维对比：索引粒度、可扩展性、适用范围、占用空间、透明性、建立维护、数据统计信息，属稳定比较结论 |
| 71 | mechanism_process | keep | GBase数据多分片部署：分片数量可配、各分片按节点顺序依次备份、降低木桶效应（节点故障性能按分片数量比例下降）、通过直接搬移分片文件实现快速在线扩容 |
| 72 | mechanism_process | keep | GBase管理节点高可用机制：元数据自动同步避免单点故障、GCware自动故障倒换保障SQL持续运行、多类日志保障节点信息同步、限定故障规模保护数据安全（超过调度集群节点总数1/2时停止工作） |
| 73 | mechanism_process | keep | GBase高可用机制：主分片文件与备份文件分置多物理节点、节点故障时自动切换至其它节点保证服务连续性、灵活多分片机制提升可用性并降低木桶效应 |
| 74 | mechanism_process | keep | GBase线性动态扩展（单分片）：数据开始重分布时创建新数据分片、新数据分布完成前原先分布仍生效保证业务不断、整个扩容过程业务一直保持连续 |
| 75 | mechanism_process | keep | GBase线性动态扩展（多分片）策略：按原有服务器数量的倍数扩展集群、将现有集群切片按策略直接拷贝到扩展节点、扩展过程中可读取数据但不可写 |
| 76 | principle_policy | keep | GBase 8a SQL 国际标准（遵循SQL92，支持SQL99与SQL2003大部分数据类型）与用法约定（关键字不区分大小写、限定词用"."分隔、默认自动提交、默认以分号结束可用DELIMITER修改） |
| 77 | fact_metric | keep | GBase标识符定义规则：数据库/表/视图/列/别名/存储过程/用户变量的最大长度（英文与中文不同）与允许字符规则，及三条注意事项 |
| 78 | principle_policy | keep | GBase标识符限定词规则：名称由标识符组成、各部分用英文句号"."分隔，以及col_name/table_name.col_name/database.table.col/虚拟集群vc与引用带特殊字符列名四种引用含义 |
| 79 | principle_policy | keep | GBase注释语法：单行注释（#与--，注释符号后至少跟一个空格）与多行注释（/*...*/）的规则与差异 |
| 80 | concept_definition | keep | GBase用户变量：会话级生命周期、对其他会话不可见、退出时自动释放，书写规则@var_name、SET定义赋值与SELECT查看语法 |
| 81 | taxonomy_framework | keep | GBase 8a MPP Cluster 支持的数据类型分类：数值型、字符型、二进制类型、日期和时间型四类及各自类型枚举 |
| 82 | fact_metric | keep | GBase 8a 字符集支持：gbk、gb18030、utf8、utf8mb4，默认utf8；gb18030在gbk基础上扩充4字节编码且express引擎预留空间影响内存；utf8处理1-3字节、utf8mb4处理1-4字节 |
| 83 | concept_definition | keep | GBase DDL定义（数据库定义语言、影响元数据、命令在所有gcluster管理节点和gnode计算节点执行并保存元数据）与DATABASE/TABLE/VIEW/INDEX支持的DDL操作对照 |
| 84 | mechanism_process | keep | GBase DDL执行逻辑：发起管理节点下发DDL命令给gcluster管理节点和gnode计算节点、各节点更新元数据与系统表、结果返回发起节点 |
| 85 | step_by_step_operation | reject | 数据库操作语法页（CREATE/DROP DATABASE、USE、SHOW databases、SELECT database()命令与回显），属分步操作说明（OPERATION_STEPS） |
| 86 | concept_definition | keep | 表的管理概念：表是关系型数据库中储存数据的基本架构、表对外为整体内部按分片以列文件形式分布存储，以及表数据四项性质（每列同类型、不同列不同属性名、列无序、行次序可变换） |
| 87 | step_by_step_operation | reject | ALTER TABLE 语法格式与参数说明表（ADD/CHANGE/MODIFY/RENAME/DROP COLUMN 等），属语法操作说明（OPERATION_STEPS） |
| 88 | mixed | keep | 混合页：ALTER TABLE 命令示例属操作步骤；注意事项（不支持改变列的数据类型、改变列属性如NOT NULL与默认值、改变表字符集，不支持COMMENT和RENAME命令）为稳定产品能力约束 |
| 89 | taxonomy_framework | keep | GBase 8a集群表类型总览：复制表（各节点名字与数据完全一致）与分布表（随机分布表、hash分布表）的结构示意 |
| 90 | taxonomy_framework | keep | GBase复制表定义与特征：存在于各个节点、名字与数据完全一致、使用REPLICATED关键字创建、不用拉表即可本地运算效率高，适用小表（维度表）与频繁参与JOIN的表 |
| 91 | taxonomy_framework | keep | GBase分布表定义与分布策略：按策略分布存储在不同主机实现分布式存储与计算、随机分布（保证各节点均匀）、Hash分布（hash运算取65526模判断分片）、默认创建随机分布表、大表推荐hash分布 |
| 92 | mixed | keep | 混合页：随机分布表与hash分布表建表语句示例属操作；其中HASH分布使用USING HASH GLOBAL、hash分布建表关键字DISTRIBUTED BY('column_name') 为稳定语法事实 |
| 93 | transition | reject | 章节过渡页（第三章GBASE基础→第四章性能优化实战，仅章节目录导航）（COVER_TOC） |
| 94 | principle_policy | keep | SQL优化本质（让同样的业务结果以更少资源完成）与四类资源视角（CPU/IO/网络/锁等待）的优化方向，及开发侧可控优化对象（SQL写法、索引设计、事务边界、返回结果集） |
| 95 | mechanism_process | keep | 一条SQL从应用到结果的五步路径（应用提交SQL→解析/改写→优化器选计划→执行器取数→返回结果）与三个优化切入点（减少输入、优化路径、减少输出） |
| 96 | mechanism_process | keep | 索引结构原理：主键索引叶子节点存整行数据、二级索引叶子节点存主键值，及主键索引与二级索引的B+树结构示意 |
| 97 | mechanism_process | keep | 索引查询逻辑（回表）：InnoDB主键索引查询可直接在聚簇索引树上定位整行，二级索引查询先定位主键值、未被覆盖时需回到主键索引树查整行即回表 |
| 98 | mechanism_process | keep | 覆盖索引原理：基于非主键索引的查询需多扫描一棵索引树，使用覆盖索引（索引包含全部目标列）是常用性能优化手段，二级索引可找到所有目标列不需回表 |
| 99 | principle_policy | keep | 覆盖索引设计原则：目标是核心查询收益与索引维护成本间平衡，围绕高频核心稳定SQL设计、覆盖过滤/排序/返回列、遵循最左前缀、控制列数字段长度、避免大字段进索引、评估写入与更新成本，及落地验证三步 |
| 100 | principle_policy | keep | 联合索引最左前缀原则：索引idx(a,b,c)下 WHERE a、a+b 可用，单独 b 不能跳过 a，a+c 中 c 仅能过滤不能定位，范围条件后后续列通常不能继续用于定位 |
| 101 | principle_policy | keep | "有索引但用不上"六类常见原因与改法：函数包裹索引列、隐式类型转换、LIKE左模糊、联合索引跳列、OR条件失控、返回/排序过大 |
| 102 | principle_policy | keep | 优化器选错索引的四类原因：统计信息不准确、数据倾斜、多个索引竞争、条件相关性，及常见处理手段（更新统计信息ANALYZE TABLE、指定optimizer hint、绑定执行计划） |
| 103 | mixed | keep | 混合页：EXPLAIN执行计划输出属操作回显；其中"使用联合索引需满足最左前缀原则、缺少联合索引最左列account_no则不满足最左前缀"为一般性结论 |
| 104 | mixed | keep | 混合页：EXPLAIN输出属操作回显；其中"模糊查询需满足最左前缀原则、'%000001'属左侧模糊匹配（匹配条件前面以%开头）、改为右侧模糊匹配可利用索引最左前缀"为一般性结论 |
| 105 | mixed | keep | 混合页：反转字段建索引的SQL示例属操作；其中"若业务必须做后缀查询则新增反转字段，将后缀匹配转换为前缀匹配从而满足最左前缀原则"为一般性方法论 |
| 106 | mixed | keep | 混合页：EXPLAIN输出属回显；其中"account_no = 6222... 时列值转换为数字比较相当于对索引列做隐式类型转换，导致无法按字符串索引精确定位"与"优化方案按字段类型传入字符串值"为一般性结论 |
| 107 | mixed | keep | 混合页：EXPLAIN输出属回显；其中"对索引列txn_time使用DATE()函数导致数据库无法直接利用idx_time索引、优化方案改写为时间范围"为一般性结论 |
| 108 | mixed | keep | 混合页：GROUP BY统计与EXPLAIN输出属回显；其中"低选择性字段（如txn_status取值少）单独建索引价值低"为一般性结论 |
| 109 | mixed | keep | 混合页：统计与EXPLAIN回显属操作；其中"低选择性字段命中大量数据即使使用索引也需扫描大量索引记录并回表，整体收益有限甚至不如全表扫描"与"结合更有区分度的字段建立联合索引"为一般性结论 |
| 110 | mixed | keep | 混合页：EXPLAIN回显属操作；其中"索引不覆盖查询字段需要回表、Extra中不会出现Using index"与"创建覆盖索引（含查询所需全部列）可减少回表"为一般性结论 |
| 111 | mixed | keep | 混合页：深分页SQL属操作示例；其中"LIMIT 50000,10 需先找到并跳过前50000行再返回后10行，深分页问题是要为这10行先扫描并丢弃大量前置数据"与"基于上一页返回结果继续翻页（游标式）优化"为一般性结论 |
| 112 | transition | reject | 结束页（谢谢！），无实质内容（COVER_TOC） |

## 统计

页判定：共 112 页；keep 102、background 1、reject 9、review 0。

reject 明细：COVER_TOC 6 页、OPERATION_STEPS 3 页。

page_class 分布：principle_policy 34、taxonomy_framework 14、mixed 14、mechanism_process 14、concept_definition 10、fact_metric 10、comparison 6、transition 4、step_by_step_operation 3、cover 1、toc 1、other 1。

知识点 103 条：kb-u-018-001 至 kb-u-018-103；其中 keep+objective 102 条、background 1 条；全部 verified=false。

题目 50 道（上限 50）：single 37、multi 8、judge 5；全部关联 keep+objective 知识点，单知识点最多 2 题。

## 判定说明

- 拒绝页：封面 p1、目录 p2、章节过渡 p19/p59/p93、结束页 p112 按 `COVER_TOC`；索引创建语句 p37、数据库操作语法 p85、ALTER TABLE 语法 p87 按 `OPERATION_STEPS`。
- 混合页只抽理论部分：p8（Java 代码示例）、p27/p28（gsql 命令回显）、p32（建表/插入/更新/删除回显）、p88（ALTER TABLE 示例）、p92（建表语句）、p103–p111（EXPLAIN 执行计划输出）均只保留一般性结论，命令与回显不抽取。
- p5 整体部署架构图（生产端/灾备端五区划分）按 background 保留，属技术部署细节，不出题。
- 规格类页面（数值/字符/二进制/日期时间类型、端口表、索引结构）按 fact_metric 保留，结论稳定不随版本变化；具体版本参数（如 b_format_version）仅作限定条件记录。
- 所有 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点 source_pages 与题目 source_ref 中。
