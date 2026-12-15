# u-016 初级/22-新增-技术平台应用（初级）（111 页）判定笔记

来源：`work/u-016/pages/pNNN.jpg` 逐页视觉复核（28 张 2×2 网格 + 关键页单页复核）；第65页为第64页重复页，已按 `DUPLICATE_LAYOUT` 记录。

| 页 | page_class | 处置 | 说明 |
| --- | --- | --- | --- |
| 1 | cover | reject | 封面页（技术平台应用（初级），中国银行软件中心，2026年5月）（COVER_TOC） |
| 2 | transition | reject | 第一篇过渡页：鸿鹄平台组件介绍（COVER_TOC） |
| 3 | toc | reject | 目录页（四章：TSF平台原理与应用、微服务网关介绍、报文统一处理及日志输出、消息队列）（COVER_TOC） |
| 4 | taxonomy_framework | keep | TSF平台简介：定义及资源管理、应用生命周期管理、微服务治理、数据化运营四类功能 |
| 5 | mechanism_process | keep | TSF服务注册与发现：Consul注册中心、自动注册与心跳机制、长轮询服务发现与本地缓存 |
| 6 | mechanism_process | keep | TSF分布式配置：配置类型、优先级、合并逻辑与使用限制 |
| 7 | mechanism_process | keep | TSF服务限流：客户端限流流程与限流规则 |
| 8 | comparison | keep | TSF服务熔断：服务/实例/API三个隔离级别及适用场景 |
| 9 | mechanism_process | keep | 客户端熔断流程与断路器Closed/Open/Half-Open状态判断 |
| 10 | step_by_step_operation | reject | TSF开发指引：SpringBoot项目改造步骤（修改pom依赖、启动类添加注解）（OPERATION_STEPS） |
| 11 | transition | reject | 第二章过渡页：微服务网关介绍（COVER_TOC） |
| 12 | concept_definition | keep | 微服务网关简介：网关定位与基于Spring Cloud Zuul的实现 |
| 13 | taxonomy_framework | keep | 微服务网关主要功能：请求转发、API管理、API治理 |
| 14 | mixed | keep | 微服务网关规范：单元化网关、Context分组、全局命名空间、双注册、命名空间配置与URL格式（界面截图仅作示例） |
| 15 | config_or_command | reject | 开发指引：安装部署（引入maven依赖）与组件启动（注解配置）（ENV_CONFIG） |
| 16 | config_or_command | reject | 开发指引：参数配置（网关路由与注册中心配置项）（ENV_CONFIG） |
| 17 | transition | reject | 第三章过渡页：报文统一处理及日志输出（COVER_TOC） |
| 18 | taxonomy_framework | keep | 报文处理组件介绍：统一报文格式、报文处理功能及联机报文四部分组成 |
| 19 | config_or_command | reject | 报文处理功能开发指引：依赖引入说明（ENV_CONFIG） |
| 20 | step_by_step_operation | reject | 报文处理功能开发指引：服务提供方代码示例与开发要求（OPERATION_STEPS） |
| 21 | step_by_step_operation | reject | 报文处理功能开发指引：服务消费方RestTemplate调用代码示例（OPERATION_STEPS） |
| 22 | taxonomy_framework | keep | 日志输出组件介绍：日志分类（监控/运营/流水/安全审计）与组件功能 |
| 23 | mechanism_process | keep | 日志输出实现原理：ServletFilter填充SLF4J MDC、Marker分类与Log4j2 pattern |
| 24 | config_or_command | reject | 日志输出功能开发指引：SDK/普通微服务/网关应用依赖引入（ENV_CONFIG） |
| 25 | config_or_command | reject | 日志输出功能开发指引：log4j2.xml配置、Appender与MarkerFilter配置（ENV_CONFIG） |
| 26 | toc | reject | 第四章过渡页/章节目录（消息队列）（COVER_TOC） |
| 27 | transition | reject | 消息队列章节过渡页（消息队列/消息中心/规范及注意事项）（COVER_TOC） |
| 28 | principle_policy | keep | 异步消息特点：松耦合、消息缓存、发布订阅模式、流量削峰 |
| 29 | fact_metric | keep | 行内常用消息队列：WebSphere MQ/Kafka/TDMQ使用场景及TDMQ定位、消息中心实现 |
| 30 | concept_definition | keep | TDMQ基本功能：发布订阅模式与异步投递 |
| 31 | mixed | keep | TDMQ Topic分区：多分区隔离单个Topic生产消费性能但无法保证顺序性（界面截图仅作示例） |
| 32 | taxonomy_framework | keep | TDMQ消费模式：Exclusive、Failover、Share三种 |
| 33 | ui_screenshot | reject | TDMQ控制台界面截图：集群管理及消息发送/消费速率查询（UI_SCREENSHOT） |
| 34 | ui_screenshot | reject | TDMQ控制台界面截图：Topic管理与消费订阅情况查询（UI_SCREENSHOT） |
| 35 | step_by_step_operation | reject | TDMQ控制台消息轨迹查询操作说明与界面截图（OPERATION_STEPS） |
| 36 | transition | reject | 消息中心章节过渡页（消息队列/消息中心/规范及注意事项）（COVER_TOC） |
| 37 | concept_definition | keep | 消息中心简介：基于TDMQ的统一消息服务能力与异地传输/同城双活/异地灾备 |
| 38 | taxonomy_framework | keep | 消息中心功能介绍：T-DDF（SDK与客户端服务）与T-MSC（消息转换/分发/运维管理） |
| 39 | taxonomy_framework | keep | 消息中心整体架构：消息生产、消息消费、运维管理、集中管理四类及基础设施 |
| 40 | mechanism_process | keep | 消息中心消息通信链路：SDK/消息转换发布方式与消息分发/SDK消费方式；rzone需消息分发 |
| 41 | config_or_command | reject | 资源申请：TDMQ资源申请流程与数据库资源评估（ENV_CONFIG） |
| 42 | comparison | keep | 消息中心SDK选择：信创轻量版与标准版SDK的使用前提、功能与包名对比 |
| 43 | transition | reject | 规范及注意事项章节过渡页（COVER_TOC） |
| 44 | principle_policy | keep | TDMQ资源要点：消息大小/堆积容量限制、不保重复与顺序、订阅注册、Topic拆分及双活配置 |
| 45 | principle_policy | keep | 消息中心使用要点：必须通过消息中心SDK访问、标准版落库客户端服务、Rzone分发、消息转换与对接要求 |
| 46 | mechanism_process | keep | 消息顺序性：顺序发送、顺序存储、顺序消费三要点；消息转换/分发不支持顺序消息 |
| 47 | mechanism_process | keep | 重复消息：消息不丢不保证不重、最终消费方幂等及生产端/消费端重复原因 |
| 48 | transition | reject | 第二篇过渡页：大数据开发技术（COVER_TOC） |
| 49 | toc | reject | 第一章过渡页/目录（Hadoop生态体系）（COVER_TOC） |
| 50 | concept_definition | keep | Hadoop简介：HDFS/MapReduce/YARN定位及高扩展性、成本低、效率高、高可靠性特点 |
| 51 | concept_definition | keep | HDFS简介：定义、特性及NameNode/DataNode/Client架构 |
| 52 | concept_definition | keep | MapReduce概论：先分再合、分而治之思想及Map/Reduce两阶段 |
| 53 | comparison | keep | MapReduce特点与局限性：易编程/扩展性/容错/离线处理；实时计算差、不能流式计算 |
| 54 | taxonomy_framework | keep | YARN概论：通用资源管理与调度平台定位及ResourceManager/NodeManager/ApplicationMaster三大组件 |
| 55 | transition | reject | 第二章过渡页/目录（大数据离线开发）（COVER_TOC） |
| 56 | fact_metric | keep | Hive介绍：Facebook开发、2008年贡献Apache及MySQL→Hadoop→Hive演进 |
| 57 | comparison | keep | Hive定位：是什么/不是什么、优势与劣势、版本事务支持说明 |
| 58 | taxonomy_framework | keep | Hive架构：用户接口模块、thrift server、Driver、Meta Store四大模块与执行流程 |
| 59 | taxonomy_framework | keep | Hive基本定义：元数据表及其说明与关联键 |
| 60 | concept_definition | keep | Spark简介：基于内存的大数据分析计算引擎及速度/易用/通用/兼容特点 |
| 61 | taxonomy_framework | keep | Spark简介：Spark Core/SQL/Streaming/MLlib/GraphX模块组成与功能 |
| 62 | mechanism_process | keep | Spark系统架构：核心角色Driver及其职责 |
| 63 | mechanism_process | keep | Spark系统架构：Executor定义、容错与两个核心功能 |
| 64 | comparison | keep | Spark系统架构：Spark on YARN的Client/Cluster模式（Driver位置）与角色分布 |
| 65 | other | reject | 重复页（与第64页内容相同）（DUPLICATE_LAYOUT） |
| 66 | transition | reject | 第三章过渡页/目录（大数据流式开发）（COVER_TOC） |
| 67 | concept_definition | keep | Kafka简介：分布式发布-订阅消息系统、起源、定位与两个作用 |
| 68 | taxonomy_framework | keep | Kafka简介：两类应用及Producers/Connectors/Stream Processors/Consumers角色 |
| 69 | taxonomy_framework | keep | Kafka术语定义：Topic/Partition/Producer/Consumer/Consumer Group/副本机制/Leader/Follower/offset |
| 70 | mechanism_process | keep | Kafka生产者和消费者：分区原因与五种分区写入策略 |
| 71 | config_or_command | reject | Kafka生产者参数配置：retries/request.timeout.ms/batch.size/buffer.memory等参数说明（ENV_CONFIG） |
| 72 | comparison | keep | Kafka消费模式：pull与push模式比较及pull超时参数timeout |
| 73 | config_or_command | reject | Kafka消费者参数配置：group.id/enable.auto.commit/auto.offset.reset等参数说明（ENV_CONFIG） |
| 74 | config_or_command | reject | Kafka消费者参数配置：offsets.retention/heartbeat/session/max.poll等参数说明（ENV_CONFIG） |
| 75 | concept_definition | keep | Flink简介：分布式流处理框架、四大核心特性及典型应用场景 |
| 76 | taxonomy_framework | keep | Flink架构：运行时架构四个组件（JobManager/ResourceManager/TaskManager/Dispatcher） |
| 77 | mechanism_process | keep | Flink架构：JobManager与TaskManager职责及slot机制 |
| 78 | mechanism_process | keep | Flink架构：ResourceManager与Dispatcher职责 |
| 79 | mechanism_process | keep | Flink架构：任务提交和组件交互九步流程 |
| 80 | transition | reject | 第三篇过渡页：前端领域编程技巧（COVER_TOC） |
| 81 | toc | reject | 目录页（前端领域编程技巧各章）（COVER_TOC） |
| 82 | other | background | 前端基础能力要求：HTML5/JavaScript/CSS3掌握程度与前端框架能力要求 |
| 83 | other | background | 前端框架能力要求：Vue/React、Angular/Ember及前后端结合方式 |
| 84 | taxonomy_framework | keep | 响应式设计与移动端适配：响应式设计原理、viewport/rem/vw/媒体查询及移动端交互优化 |
| 85 | principle_policy | keep | 性能优化策略及实践：前端资源优化、浏览器渲染性能调优与Webpack配置优化 |
| 86 | transition | reject | 第二章过渡页：前后端协作与数据交互（COVER_TOC） |
| 87 | other | background | 接口文档阅读与理解能力：阅读文档、理解接口功能、及时反馈问题 |
| 88 | comparison | keep | AJAX/Fetch/Axios技术选型：三者特点与适用场景对比 |
| 89 | mechanism_process | keep | 数据格式处理及错误处理机制：JSON/XML解析转换、统一错误处理、try-catch异常捕获 |
| 90 | other | background | 前后端联调技巧和经验分享：联调流程、沟通反馈、模拟数据、总结分享 |
| 91 | transition | reject | 第三章过渡页：前端工程化与自动化工具（COVER_TOC） |
| 92 | comparison | keep | Webpack/Vite构建工具使用经验：Webpack配置优化与Vite特性及选型 |
| 93 | mechanism_process | keep | ESLint/Prettier代码格式化工具：规则配置、自动格式化与代码质量检查 |
| 94 | mechanism_process | keep | 自动化测试框架Jest/Cypress：Jest单元/集成测试与Cypress端到端测试 |
| 95 | mechanism_process | keep | CI/CD流水线集成和部署经验：流程、工具及自动化构建测试部署 |
| 96 | transition | reject | 第四章过渡页：用户体验与交互设计原则（COVER_TOC） |
| 97 | principle_policy | keep | 用户界面设计原则：一致性、简洁明了、灵活性、稳定性 |
| 98 | principle_policy | keep | 动画效果实现及性能考量：效果选择、性能优化、兼容性处理、防止过度使用 |
| 99 | principle_policy | keep | 可访问性支持（无障碍设计）：语义化标签、键盘导航、辅助技术兼容、色彩和对比度 |
| 100 | taxonomy_framework | keep | 国际化支持方案：语言切换、本地化适配、字符编码、国际化测试 |
| 101 | transition | reject | 第五章过渡页：浏览器兼容性与问题解决（COVER_TOC） |
| 102 | comparison | keep | 主流浏览器特性差异：渲染引擎、JavaScript引擎、CSS支持差异 |
| 103 | mechanism_process | keep | 兼容性问题定位及解决方案：兼容性测试工具、用户反馈分析、兼容性策略与修复方案 |
| 104 | concept_definition | keep | Polyfill技术使用经验：概念、选择、注意事项与自定义Polyfill |
| 105 | mechanism_process | keep | 浏览器调试技巧：开发者工具、JavaScript调试、CSS调试、响应式调试 |
| 106 | transition | reject | 章节过渡页：团队协作与沟通能力提升（COVER_TOC） |
| 107 | mechanism_process | keep | Git版本控制使用经验：常用命令、分支管理策略、协作流程 |
| 108 | principle_policy | keep | 代码评审流程参与和贡献：评审建议、关注可读性/可维护性/性能、持续学习 |
| 109 | other | background | 跨部门沟通协作能力提升：了解流程需求、建立联系、解决问题、提升沟通协作 |
| 110 | other | background | 持续学习和分享精神培养：关注技术、参加分享、鼓励探索 |
| 111 | transition | reject | 致谢页（COVER_TOC） |

页判定汇总：keep 68、background 6、reject 37、review 0，共 111 页。

知识点 43 条：objective 41 条，background 2 条。
题目 45 道：single 29、multi 9、judge 7；全部关联 keep+objective 知识点，每个知识点最多 2 题，总题数 ≤ 50。
