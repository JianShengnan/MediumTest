#!/usr/bin/env python3
"""u-016（初级/22-新增-技术平台应用（初级），111页）产出构建脚本。
内容来源：shard-05 对 111 页页图的逐页视觉判定（work/u-016/grids 全部 28 张网格）
与关键页单页复核（work/u-016/pages/pNNN.jpg）。
"""
import json
import os

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-016'
LEVEL = '初级'
COURSE = '技术平台应用'
PDF = 'pdfs/初级/22-新增-技术平台应用（初级）.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'

# ---------- L1 页判定（111页） ----------
PAGES = [
    (1, 'cover', 'reject', '封面页（技术平台应用（初级），中国银行软件中心，2026年5月）', 'COVER_TOC'),
    (2, 'transition', 'reject', '第一篇过渡页：鸿鹄平台组件介绍', 'COVER_TOC'),
    (3, 'toc', 'reject', '目录页（四章：TSF平台原理与应用、微服务网关介绍、报文统一处理及日志输出、消息队列）', 'COVER_TOC'),
    (4, 'taxonomy_framework', 'keep', 'TSF平台简介：定义及资源管理、应用生命周期管理、微服务治理、数据化运营四类功能', None),
    (5, 'mechanism_process', 'keep', 'TSF服务注册与发现：Consul注册中心、自动注册与心跳机制、长轮询服务发现与本地缓存', None),
    (6, 'mechanism_process', 'keep', 'TSF分布式配置：配置类型、优先级、合并逻辑与使用限制', None),
    (7, 'mechanism_process', 'keep', 'TSF服务限流：客户端限流流程与限流规则', None),
    (8, 'comparison', 'keep', 'TSF服务熔断：服务/实例/API三个隔离级别及适用场景', None),
    (9, 'mechanism_process', 'keep', '客户端熔断流程与断路器Closed/Open/Half-Open状态判断', None),
    (10, 'step_by_step_operation', 'reject', 'TSF开发指引：SpringBoot项目改造步骤（修改pom依赖、启动类添加注解）', 'OPERATION_STEPS'),
    (11, 'transition', 'reject', '第二章过渡页：微服务网关介绍', 'COVER_TOC'),
    (12, 'concept_definition', 'keep', '微服务网关简介：网关定位与基于Spring Cloud Zuul的实现', None),
    (13, 'taxonomy_framework', 'keep', '微服务网关主要功能：请求转发、API管理、API治理', None),
    (14, 'mixed', 'keep', '微服务网关规范：单元化网关、Context分组、全局命名空间、双注册、命名空间配置与URL格式（界面截图仅作示例）', None),
    (15, 'config_or_command', 'reject', '开发指引：安装部署（引入maven依赖）与组件启动（注解配置）', 'ENV_CONFIG'),
    (16, 'config_or_command', 'reject', '开发指引：参数配置（网关路由与注册中心配置项）', 'ENV_CONFIG'),
    (17, 'transition', 'reject', '第三章过渡页：报文统一处理及日志输出', 'COVER_TOC'),
    (18, 'taxonomy_framework', 'keep', '报文处理组件介绍：统一报文格式、报文处理功能及联机报文四部分组成', None),
    (19, 'config_or_command', 'reject', '报文处理功能开发指引：依赖引入说明', 'ENV_CONFIG'),
    (20, 'step_by_step_operation', 'reject', '报文处理功能开发指引：服务提供方代码示例与开发要求', 'OPERATION_STEPS'),
    (21, 'step_by_step_operation', 'reject', '报文处理功能开发指引：服务消费方RestTemplate调用代码示例', 'OPERATION_STEPS'),
    (22, 'taxonomy_framework', 'keep', '日志输出组件介绍：日志分类（监控/运营/流水/安全审计）与组件功能', None),
    (23, 'mechanism_process', 'keep', '日志输出实现原理：ServletFilter填充SLF4J MDC、Marker分类与Log4j2 pattern', None),
    (24, 'config_or_command', 'reject', '日志输出功能开发指引：SDK/普通微服务/网关应用依赖引入', 'ENV_CONFIG'),
    (25, 'config_or_command', 'reject', '日志输出功能开发指引：log4j2.xml配置、Appender与MarkerFilter配置', 'ENV_CONFIG'),
    (26, 'toc', 'reject', '第四章过渡页/章节目录（消息队列）', 'COVER_TOC'),
    (27, 'transition', 'reject', '消息队列章节过渡页（消息队列/消息中心/规范及注意事项）', 'COVER_TOC'),
    (28, 'principle_policy', 'keep', '异步消息特点：松耦合、消息缓存、发布订阅模式、流量削峰', None),
    (29, 'fact_metric', 'keep', '行内常用消息队列：WebSphere MQ/Kafka/TDMQ使用场景及TDMQ定位、消息中心实现', None),
    (30, 'concept_definition', 'keep', 'TDMQ基本功能：发布订阅模式与异步投递', None),
    (31, 'mixed', 'keep', 'TDMQ Topic分区：多分区隔离单个Topic生产消费性能但无法保证顺序性（界面截图仅作示例）', None),
    (32, 'taxonomy_framework', 'keep', 'TDMQ消费模式：Exclusive、Failover、Share三种', None),
    (33, 'ui_screenshot', 'reject', 'TDMQ控制台界面截图：集群管理及消息发送/消费速率查询', 'UI_SCREENSHOT'),
    (34, 'ui_screenshot', 'reject', 'TDMQ控制台界面截图：Topic管理与消费订阅情况查询', 'UI_SCREENSHOT'),
    (35, 'step_by_step_operation', 'reject', 'TDMQ控制台消息轨迹查询操作说明与界面截图', 'OPERATION_STEPS'),
    (36, 'transition', 'reject', '消息中心章节过渡页（消息队列/消息中心/规范及注意事项）', 'COVER_TOC'),
    (37, 'concept_definition', 'keep', '消息中心简介：基于TDMQ的统一消息服务能力与异地传输/同城双活/异地灾备', None),
    (38, 'taxonomy_framework', 'keep', '消息中心功能介绍：T-DDF（SDK与客户端服务）与T-MSC（消息转换/分发/运维管理）', None),
    (39, 'taxonomy_framework', 'keep', '消息中心整体架构：消息生产、消息消费、运维管理、集中管理四类及基础设施', None),
    (40, 'mechanism_process', 'keep', '消息中心消息通信链路：SDK/消息转换发布方式与消息分发/SDK消费方式；rzone需消息分发', None),
    (41, 'config_or_command', 'reject', '资源申请：TDMQ资源申请流程与数据库资源评估', 'ENV_CONFIG'),
    (42, 'comparison', 'keep', '消息中心SDK选择：信创轻量版与标准版SDK的使用前提、功能与包名对比', None),
    (43, 'transition', 'reject', '规范及注意事项章节过渡页', 'COVER_TOC'),
    (44, 'principle_policy', 'keep', 'TDMQ资源要点：消息大小/堆积容量限制、不保重复与顺序、订阅注册、Topic拆分及双活配置', None),
    (45, 'principle_policy', 'keep', '消息中心使用要点：必须通过消息中心SDK访问、标准版落库客户端服务、Rzone分发、消息转换与对接要求', None),
    (46, 'mechanism_process', 'keep', '消息顺序性：顺序发送、顺序存储、顺序消费三要点；消息转换/分发不支持顺序消息', None),
    (47, 'mechanism_process', 'keep', '重复消息：消息不丢不保证不重、最终消费方幂等及生产端/消费端重复原因', None),
    (48, 'transition', 'reject', '第二篇过渡页：大数据开发技术', 'COVER_TOC'),
    (49, 'toc', 'reject', '第一章过渡页/目录（Hadoop生态体系）', 'COVER_TOC'),
    (50, 'concept_definition', 'keep', 'Hadoop简介：HDFS/MapReduce/YARN定位及高扩展性、成本低、效率高、高可靠性特点', None),
    (51, 'concept_definition', 'keep', 'HDFS简介：定义、特性及NameNode/DataNode/Client架构', None),
    (52, 'concept_definition', 'keep', 'MapReduce概论：先分再合、分而治之思想及Map/Reduce两阶段', None),
    (53, 'comparison', 'keep', 'MapReduce特点与局限性：易编程/扩展性/容错/离线处理；实时计算差、不能流式计算', None),
    (54, 'taxonomy_framework', 'keep', 'YARN概论：通用资源管理与调度平台定位及ResourceManager/NodeManager/ApplicationMaster三大组件', None),
    (55, 'transition', 'reject', '第二章过渡页/目录（大数据离线开发）', 'COVER_TOC'),
    (56, 'fact_metric', 'keep', 'Hive介绍：Facebook开发、2008年贡献Apache及MySQL→Hadoop→Hive演进', None),
    (57, 'comparison', 'keep', 'Hive定位：是什么/不是什么、优势与劣势、版本事务支持说明', None),
    (58, 'taxonomy_framework', 'keep', 'Hive架构：用户接口模块、thrift server、Driver、Meta Store四大模块与执行流程', None),
    (59, 'taxonomy_framework', 'keep', 'Hive基本定义：元数据表及其说明与关联键', None),
    (60, 'concept_definition', 'keep', 'Spark简介：基于内存的大数据分析计算引擎及速度/易用/通用/兼容特点', None),
    (61, 'taxonomy_framework', 'keep', 'Spark简介：Spark Core/SQL/Streaming/MLlib/GraphX模块组成与功能', None),
    (62, 'mechanism_process', 'keep', 'Spark系统架构：核心角色Driver及其职责', None),
    (63, 'mechanism_process', 'keep', 'Spark系统架构：Executor定义、容错与两个核心功能', None),
    (64, 'comparison', 'keep', 'Spark系统架构：Spark on YARN的Client/Cluster模式（Driver位置）与角色分布', None),
    (65, 'other', 'reject', '重复页（与第64页内容相同）', 'DUPLICATE_LAYOUT'),
    (66, 'transition', 'reject', '第三章过渡页/目录（大数据流式开发）', 'COVER_TOC'),
    (67, 'concept_definition', 'keep', 'Kafka简介：分布式发布-订阅消息系统、起源、定位与两个作用', None),
    (68, 'taxonomy_framework', 'keep', 'Kafka简介：两类应用及Producers/Connectors/Stream Processors/Consumers角色', None),
    (69, 'taxonomy_framework', 'keep', 'Kafka术语定义：Topic/Partition/Producer/Consumer/Consumer Group/副本机制/Leader/Follower/offset', None),
    (70, 'mechanism_process', 'keep', 'Kafka生产者和消费者：分区原因与五种分区写入策略', None),
    (71, 'config_or_command', 'reject', 'Kafka生产者参数配置：retries/request.timeout.ms/batch.size/buffer.memory等参数说明', 'ENV_CONFIG'),
    (72, 'comparison', 'keep', 'Kafka消费模式：pull与push模式比较及pull超时参数timeout', None),
    (73, 'config_or_command', 'reject', 'Kafka消费者参数配置：group.id/enable.auto.commit/auto.offset.reset等参数说明', 'ENV_CONFIG'),
    (74, 'config_or_command', 'reject', 'Kafka消费者参数配置：offsets.retention/heartbeat/session/max.poll等参数说明', 'ENV_CONFIG'),
    (75, 'concept_definition', 'keep', 'Flink简介：分布式流处理框架、四大核心特性及典型应用场景', None),
    (76, 'taxonomy_framework', 'keep', 'Flink架构：运行时架构四个组件（JobManager/ResourceManager/TaskManager/Dispatcher）', None),
    (77, 'mechanism_process', 'keep', 'Flink架构：JobManager与TaskManager职责及slot机制', None),
    (78, 'mechanism_process', 'keep', 'Flink架构：ResourceManager与Dispatcher职责', None),
    (79, 'mechanism_process', 'keep', 'Flink架构：任务提交和组件交互九步流程', None),
    (80, 'transition', 'reject', '第三篇过渡页：前端领域编程技巧', 'COVER_TOC'),
    (81, 'toc', 'reject', '目录页（前端领域编程技巧各章）', 'COVER_TOC'),
    (82, 'other', 'background', '前端基础能力要求：HTML5/JavaScript/CSS3掌握程度与前端框架能力要求', None),
    (83, 'other', 'background', '前端框架能力要求：Vue/React、Angular/Ember及前后端结合方式', None),
    (84, 'taxonomy_framework', 'keep', '响应式设计与移动端适配：响应式设计原理、viewport/rem/vw/媒体查询及移动端交互优化', None),
    (85, 'principle_policy', 'keep', '性能优化策略及实践：前端资源优化、浏览器渲染性能调优与Webpack配置优化', None),
    (86, 'transition', 'reject', '第二章过渡页：前后端协作与数据交互', 'COVER_TOC'),
    (87, 'other', 'background', '接口文档阅读与理解能力：阅读文档、理解接口功能、及时反馈问题', None),
    (88, 'comparison', 'keep', 'AJAX/Fetch/Axios技术选型：三者特点与适用场景对比', None),
    (89, 'mechanism_process', 'keep', '数据格式处理及错误处理机制：JSON/XML解析转换、统一错误处理、try-catch异常捕获', None),
    (90, 'other', 'background', '前后端联调技巧和经验分享：联调流程、沟通反馈、模拟数据、总结分享', None),
    (91, 'transition', 'reject', '第三章过渡页：前端工程化与自动化工具', 'COVER_TOC'),
    (92, 'comparison', 'keep', 'Webpack/Vite构建工具使用经验：Webpack配置优化与Vite特性及选型', None),
    (93, 'mechanism_process', 'keep', 'ESLint/Prettier代码格式化工具：规则配置、自动格式化与代码质量检查', None),
    (94, 'mechanism_process', 'keep', '自动化测试框架Jest/Cypress：Jest单元/集成测试与Cypress端到端测试', None),
    (95, 'mechanism_process', 'keep', 'CI/CD流水线集成和部署经验：流程、工具及自动化构建测试部署', None),
    (96, 'transition', 'reject', '第四章过渡页：用户体验与交互设计原则', 'COVER_TOC'),
    (97, 'principle_policy', 'keep', '用户界面设计原则：一致性、简洁明了、灵活性、稳定性', None),
    (98, 'principle_policy', 'keep', '动画效果实现及性能考量：效果选择、性能优化、兼容性处理、防止过度使用', None),
    (99, 'principle_policy', 'keep', '可访问性支持（无障碍设计）：语义化标签、键盘导航、辅助技术兼容、色彩和对比度', None),
    (100, 'taxonomy_framework', 'keep', '国际化支持方案：语言切换、本地化适配、字符编码、国际化测试', None),
    (101, 'transition', 'reject', '第五章过渡页：浏览器兼容性与问题解决', 'COVER_TOC'),
    (102, 'comparison', 'keep', '主流浏览器特性差异：渲染引擎、JavaScript引擎、CSS支持差异', None),
    (103, 'mechanism_process', 'keep', '兼容性问题定位及解决方案：兼容性测试工具、用户反馈分析、兼容性策略与修复方案', None),
    (104, 'concept_definition', 'keep', 'Polyfill技术使用经验：概念、选择、注意事项与自定义Polyfill', None),
    (105, 'mechanism_process', 'keep', '浏览器调试技巧：开发者工具、JavaScript调试、CSS调试、响应式调试', None),
    (106, 'transition', 'reject', '章节过渡页：团队协作与沟通能力提升', 'COVER_TOC'),
    (107, 'mechanism_process', 'keep', 'Git版本控制使用经验：常用命令、分支管理策略、协作流程', None),
    (108, 'principle_policy', 'keep', '代码评审流程参与和贡献：评审建议、关注可读性/可维护性/性能、持续学习', None),
    (109, 'other', 'background', '跨部门沟通协作能力提升：了解流程需求、建立联系、解决问题、提升沟通协作', None),
    (110, 'other', 'background', '持续学习和分享精神培养：关注技术、参加分享、鼓励探索', None),
    (111, 'transition', 'reject', '致谢页', 'COVER_TOC'),
]


# ---------- 知识点 ----------
def K(kid, title, pages, pcls, disp, examability, evidence, points, chart, traps):
    return dict(kid=kid, title=title, pages=pages, pcls=pcls, disp=disp,
                examability=examability, evidence=evidence, points=points,
                chart=chart, traps=traps)


KBS = [
K('kb-u-016-001', 'TSF平台定位与核心功能',
  [4], 'taxonomy_framework', 'keep', 'objective',
  '第4页“TSF平台简介”定义与四类功能列表及架构图。',
  '腾讯微服务平台（Tencent Service Framework，TSF）是一个围绕着应用和微服务的PaaS平台，提供应用全生命周期管理、数据化运营、立体化监控和服务治理等功能。TSF拥抱Spring Cloud、Service Mesh微服务框架，帮助企业客户解决传统集中式架构转型的困难，打造大规模高可用的分布式服务架构，实现业务、产品的快速落地。资源管理包括集群（网络隔离）、命名空间（服务调用）、部署组（操作单元）；应用生命周期管理包括应用部署、应用启停、弹性扩缩容、程序版本管理、分布式配置；微服务治理包括微服务列表、微服务详情、服务限流、服务路由、服务熔断；数据化运营包括业务日志、服务依赖拓扑图、调用链详情、微服务统计数据、监控告警。',
  '| 功能域 | 主要内容 |\n| --- | --- |\n| 资源管理 | 集群（网络隔离）、命名空间（服务调用）、部署组（操作单元） |\n| 应用生命周期管理 | 应用部署、应用启停、弹性扩缩容、程序版本管理、分布式配置 |\n| 微服务治理 | 微服务列表、微服务详情、服务限流、服务路由、服务熔断 |\n| 数据化运营 | 业务日志、服务依赖拓扑图、调用链详情、微服务统计数据、监控告警 |',
  'TSF是围绕应用和微服务的PaaS平台而非数据库或消息中间件；集群/命名空间/部署组属于资源管理；分布式配置属于应用生命周期管理，限流/路由/熔断属于微服务治理。'),

K('kb-u-016-002', 'TSF服务注册发现与本地缓存',
  [5], 'mechanism_process', 'keep', 'objective',
  '第5页“TSF关键功能-服务注册与发现”：Consul注册中心、服务注册和心跳机制、服务发现和本地缓存及交互流程图。',
  '单个TSF平台内支持应用高可用能力主要基于TSF的Consul注册中心实现。服务注册和心跳机制：支持服务自动注册和发现，服务请求方启动时自动注册到Consul，无须配置注册中心地址即可使用；服务运行过程中通过TSF SDK定时向TSF consul上报健康状态（心跳机制）。服务发现和本地缓存：请求方通过TSF SDK与TSF consul建立连接（长轮询订阅机制），可准实时感知服务提供方实例下线，并将服务提供方最新的实例列表缓存在本地内存和本地文件中，当TSF consul异常时，通过本地缓存仍能正常调用下游服务。',
  '| 交互步骤 | 交互方向 | 说明 |\n| --- | --- | --- |\n| 1.服务注册/反注册 | TSF SDK（服务提供方）→Consul注册中心 | 请求方启动时自动注册，无须配置注册中心地址 |\n| 2.服务发现 | Consul注册中心→TSF SDK（服务请求方） | 长轮询订阅，准实时感知实例下线 |\n| 3. Http调用 | 服务请求方→服务提供方 | 通过长轮询发现后调用下游 |\n| 4.心跳上报 | TSF SDK（服务提供方）→Consul注册中心 | 定时上报健康状态，心跳机制 |',
  '注册中心是Consul；服务请求方启动时自动注册且无须配置注册中心地址；实例列表缓存在本地内存和本地文件，Consul异常时仍可凭本地缓存调用下游服务。'),

K('kb-u-016-003', 'TSF分布式配置管理',
  [6], 'mechanism_process', 'keep', 'objective',
  '第6页“TSF关键功能-分布式配置”：配置类型、优先级、合并逻辑、配置使用限制及配置类型对比表。',
  '分布式配置管理：配置类型包括应用配置、全局配置、文件配置；配置优先级为应用配置 > 全局配置 > JVM启动参数 > JAR包本地配置；配置合并逻辑为远程配置和本地配置中不同名key合并、同名key以高优先级为准、多份远程配置根据发布时间合并。配置使用限制：单个应用在consul上的总配置大小不能超过512k；单个应用配置项key数量最多100个；文件配置单个配置最大上限500K。应用配置动态更新Spring Cloud或者Dubbo应用内的配置，适用于Spring Cloud或Dubbo应用，关联对象为应用，发布对象为应用关联的部署组；全局配置同样动态更新Spring Cloud或Dubbo应用内的配置，关联对象与发布对象均为命名空间；文件配置将文件配置发布到实例指定路径、发布成功后触发回调，适用任何应用类型，关联对象为应用，发布对象为应用关联的部署组。',
  '| 配置类型 | 功能说明 | 适用应用类型 | 关联对象 | 发布对象 |\n| --- | --- | --- | --- | --- |\n| 应用配置 | 动态更新Spring Cloud或者Dubbo应用内的配置 | Spring Cloud或Dubbo应用 | 应用 | 应用关联的部署组 |\n| 全局配置 | 动态更新Spring Cloud或者Dubbo应用内的配置 | Spring Cloud或Dubbo应用 | 命名空间 | 命名空间 |\n| 文件配置 | 将文件配置发布到实例指定路径，发布成功后触发回调 | 任何应用类型 | 应用 | 应用关联的部署组 |',
  '优先级由高到低为应用配置、全局配置、JVM启动参数、JAR包本地配置；文件配置适用任何应用类型；单个应用consul总配置上限512k、key最多100个、文件配置上限500K。'),

K('kb-u-016-004', 'TSF服务限流机制',
  [7], 'mechanism_process', 'keep', 'objective',
  '第7页“TSF关键功能-服务限流”：客户端限流流程、限流规则与限流交互示意图。',
  '服务限流：客户端限流流程为①用户在控制台添加并发布限流规则；②控制台下发限流规则到配置中心；③TSF客户端限流模块定时长轮询到配置中心取限流规则；④消费方发起交易，请求头中标识身份（系统标签/自定义标签）；⑤请求发到服务方，限流模块做限流判断；⑥拒绝或放行请求。限流规则：可启用多条限流规则；满足任意一条限流规则，即触发限流逻辑。说明：在T-CAM为服务方添加限流规则，限流规则在服务方起作用。',
  '| 限流判断要素 | 说明 |\n| --- | --- |\n| 规则来源 | 控制台添加并发布限流规则，下发至配置中心，TSF客户端限流模块定时长轮询获取 |\n| 身份标识 | 消费方请求头中标识身份（系统标签/自定义标签） |\n| 规则生效位置 | 在T-CAM为服务方添加限流规则，限流规则在服务方起作用 |\n| 多规则逻辑 | 可启用多条限流规则，满足任意一条即触发限流逻辑 |',
  '限流规则在服务方起作用（对比：熔断规则在调用方起作用）；多条限流规则满足任意一条即触发；请求头标识身份为系统标签/自定义标签。'),

K('kb-u-016-005', 'TSF服务熔断与断路器状态',
  [8, 9], 'comparison', 'keep', 'objective',
  '第8页“TSF关键功能-服务熔断”隔离级别对比表；第9页“客户端熔断流程”及断路器状态说明。',
  '服务熔断隔离级别支持服务、实例、API三个级别：服务级别请求统计范围为下游目标服务的所有实例的所有API，熔断对象为服务，适用于下游服务属于不主要的业务、可熔断所有实例；实例级别请求统计范围为下游目标服务的单个实例的所有API，熔断对象为达到熔断触发条件的实例，适用于下游服务属于比较重要的业务、只对异常的实例进行熔断，避免所有实例被熔断后导致服务雪崩；API级别请求统计范围为下游目标服务的所有实例的指定API，熔断对象为达到熔断触发条件的单个API，适用于下游服务不同API的重要程度不同、需要根据不同API设置不同熔断策略。说明：在T-CAM为调用方添加熔断规则，熔断规则在调用方起作用。客户端熔断流程：用户在控制台添加并发布熔断规则→控制台下发熔断规则到配置中心→TSF客户端熔断模块定时长轮询到配置中心取熔断规则→消费方发起交易→熔断模块先对servers进行过滤，筛选出没有触发断路器打开的servers（实例级别的熔断）→从筛选出的servers中轮询选择一个目的地server→根据当前断路器的状态判断是否允许交易发到服务方：Closed允许交易发到目的地server；Open不允许交易发到目的地server；Half-Open放行部分交易到目的地server→根据调用server的结果做进一步处理，包括更新失败请求数和慢请求数，判断错误和慢请求是否超过设置的阈值，熔断器状态变更等。',
  '| 隔离级别 | 请求统计范围 | 熔断对象 | 适用场景 |\n| --- | --- | --- | --- |\n| 服务 | 下游目标服务的所有实例的所有API | 服务 | 下游服务属于不主要的业务，可以熔断所有实例 |\n| 实例 | 下游目标服务的单个实例的所有API | 达到熔断触发条件的实例 | 下游服务属于比较重要的业务，只对异常的实例进行熔断，避免所有实例被熔断后导致服务雪崩 |\n| API | 下游目标服务的所有实例的指定API | 达到熔断触发条件的单个API | 下游服务不同API的重要程度不同，需要根据不同API设置不同的熔断策略 |\n\n| 断路器状态 | 交易处理 |\n| --- | --- |\n| Closed | 允许交易发到目的地server |\n| Open | 不允许交易发到目的地server |\n| Half-Open | 放行部分交易到目的地server |',
  '熔断规则在调用方起作用（限流规则在服务方）；服务/实例/API三级隔离；Closed允许、Open不允许、Half-Open放行部分交易。'),

K('kb-u-016-006', '微服务网关定位与主要功能',
  [12, 13], 'concept_definition', 'keep', 'objective',
  '第12页“微服务网关简介”定义与组件调用示意图；第13页“主要功能”三项功能说明。',
  '微服务网关是微服务架构中的重要组件，微服务网关作为后台架构的入口，提供了路由转发、API管理、访问过滤器等作用。TSF中的微服务网关基于Spring Cloud中的Zuul实现，提供了符合微服务体系的灵活可自定义的网关功能。主要功能：①请求转发：是微服务网关的基本功能；TSF中的微服务网关可以通过页面配置灵活配置需要被转发请求的微服务API；微服务网关会及时从注册中心感知后端服务节点健康状况，保证在后端服务节点变动情况下请求不中断。②API管理：微服务网关集中管理了所有需要对外暴露的API，帮助用户进行API的生命周期管理。③API治理：一些公共的业务处理逻辑可以集中在微服务网关上来减轻后端服务的压力；一些基本功能如统一第三方鉴权、密钥对鉴权、限流、跨域等功能可以集中在网关上实现。',
  '| 主要功能 | 说明 |\n| --- | --- |\n| 请求转发 | 微服务网关的基本功能；可通过页面配置灵活配置需要被转发请求的微服务API；从注册中心感知后端服务节点健康状况 |\n| API管理 | 集中管理所有需要对外暴露的API，帮助用户进行API的生命周期管理 |\n| API治理 | 公共业务处理逻辑集中在网关，减轻后端服务压力；如统一第三方鉴权、密钥对鉴权、限流、跨域等 |\n\n组件调用关系示意：组件1→网关1→微服务A/B/C→API；组件2→网关2→微服务D/E/F→API。',
  'TSF微服务网关基于Spring Cloud Zuul实现；请求转发是基本功能；统一第三方鉴权、密钥对鉴权、限流、跨域属于API治理，不是请求转发。'),

K('kb-u-016-007', '微服务网关规范',
  [14], 'mixed', 'keep', 'objective',
  '第14页“微服务网关规范”规范条目与组件网关示意图（左下方网关服务列表界面截图仅作示例，不抽取界面字段）。',
  '网关：特指单元化下的网关，对于每个组件在每个单元都有自己的网关用来接收外部组件或者跨单元访问的请求，即每个组件至少有一个网关。TSF上的应用组件需要部署网关应用，并设置访问分组Context，通过分组对外暴露API；组件内调用的所有API只能导入一个网关分组中，此网关分组名称建议是【6位组件编码-CTX】；组件间调用的API可以导入多个网关分组。网关应用应该部署在TSF全局命名空间。网关应用采用双注册的形式，同时注册到consul注册中心和isofa注册中心。必须在配置文件中指定下游服务的命名空间名称：transaction.route.namespace=xxx。网关的服务名必须严格按照二层规范《中国银行分布式应用资源命名实施策略》命名。目前TSF网关只支持zuul，只支持http协议，其他协议处理需要通过其他前置组件进行处理。调用微服务网关的API时，调用的URL为http://微服务网关服务名/网关访问context/服务编码/接口版本号/接口编码。',
  '| 规范项 | 要求 |\n| --- | --- |\n| 网关定义 | 特指单元化下的网关；每个组件在每个单元都有自己的网关，每个组件至少有一个网关 |\n| 访问分组Context | 组件内调用的所有API只能导入一个网关分组，分组名称建议【6位组件编码-CTX】；组件间调用的API可导入多个网关分组 |\n| 部署与注册 | 部署在TSF全局命名空间；采用双注册，同时注册到consul注册中心和isofa注册中心 |\n| 下游命名空间 | 配置文件中指定transaction.route.namespace=xxx |\n| 服务名规范 | 严格按照二层规范《中国银行分布式应用资源命名实施策略》命名 |\n| 协议支持 | 目前TSF网关只支持zuul，只支持http协议，其他协议需通过其他前置组件处理 |\n| 调用URL | http://微服务网关服务名/网关访问context/服务编码/接口版本号/接口编码 |',
  '每个组件至少有一个网关；组件内所有API只能导入一个网关分组，组件间API可导入多个分组；网关应用部署在TSF全局命名空间并双注册consul和isofa；调用URL按“网关服务名/网关访问context/服务编码/接口版本号/接口编码”拼接。'),

K('kb-u-016-008', '报文处理组件与联机报文组成',
  [18], 'taxonomy_framework', 'keep', 'objective',
  '第18页“报文处理组件介绍”：报文统一处理说明、联机报文组成表及Request/Response字段结构图。',
  '报文统一处理：联机交易需使用统一的报文格式。报文处理组件的主要功能包含报文头部分参数的自动填充、跨组件访问身份鉴权值填充、将企架报文头相关数据项填充到交易上下文等功能。联机报文组成：报文头为报文处理、路由、跟踪及状态相关的技术信息；报文体为联机交易的相关业务信息；报文鉴别信息用于识别报文在传递过程中是否被篡改，是无含义无序的字母、数字组合的字符串；报文附件信息为随报文携带的非结构化信息，如图片、音频等。Request请求报文结构包括ReqHeader（请求报文头）、ReqBody（请求报文体）、ReqMsgAuth（请求报文鉴别信息）、ReqAttach（请求报文附加信息）；Response响应报文结构对应RespHeader、RespBody、RespMsgAuth、RespAttach。',
  '| 联机报文组成 | 说明 |\n| --- | --- |\n| 报文头 | 报文处理、路由、跟踪及状态相关的技术信息 |\n| 报文体 | 联机交易的相关业务信息 |\n| 报文鉴别信息 | 用于识别报文在传递过程中是否被篡改，无含义无序的字母、数字组合的字符串 |\n| 报文附件信息 | 随报文携带的非结构化信息，如图片、音频等 |\n\n| Request字段 | 含义 | Response字段 | 含义 |\n| --- | --- | --- | --- |\n| ReqHeader | 请求报文头 | RespHeader | 响应报文头 |\n| ReqBody | 请求报文体 | RespBody | 响应报文体 |\n| ReqMsgAuth | 请求报文鉴别信息 | RespMsgAuth | 响应报文鉴别信息 |\n| ReqAttach | 请求报文附加信息 | RespAttach | 响应报文附加信息 |',
  '报文鉴别信息用于识别是否被篡改，是无含义无序的字母、数字组合字符串；报文头是技术信息，报文体是业务信息；报文附件信息是非结构化信息。'),

K('kb-u-016-009', '日志输出组件与日志分类',
  [22], 'taxonomy_framework', 'keep', 'objective',
  '第22页“日志输出组件介绍”：日志输出定位、四类日志定义与组件功能列表。',
  '日志输出为分布式架构下的各应用提供统一的日志输出能力。日志分类：监控日志记录应用系统运行中出现的异常信息；运营日志记录交易相关的业务信息，来反映交易的相关业务属性，各应用根据自身的业务特点，可以记录商户类型、卡类型、交易类型、省份等业务属性信息，便于进行业务运营角度的统计与分析；流水日志实现端到端应用交易监控，记录交易在路径上各系统上的进出时间、执行状态等流水信息；安全审计日志用于安全事件分析使用的应用系统日志。以上四类规范日志的具体打印内容和使用要求参见《中国银行应用系统联机日志实施策略》《中国银行应用系统安全审计日志记录实施策略》。组件功能：微服务网关提供跨组件访问自动打印流水日志的功能；普通服务和微服务网关提供监控日志、运营日志和审计日志的Marker，便于应用打印对应类型的标准日志；支持url过滤功能，支持仅配置在url清单中的请求打印日志；日志输出支持日志分类打印，支持不同类型日志打印到不同的日志输出媒介（控制台、不同文件中）。',
  '| 日志类型 | 定义 |\n| --- | --- |\n| 监控日志 | 记录应用系统运行中出现的异常信息 |\n| 运营日志 | 记录交易相关的业务信息（商户类型、卡类型、交易类型、省份等），便于业务运营统计与分析 |\n| 流水日志 | 实现端到端应用交易监控，记录交易在路径上各系统上的进出时间、执行状态等流水信息 |\n| 安全审计日志 | 用于安全事件分析使用的应用系统日志 |\n\n| 组件功能 | 说明 |\n| --- | --- |\n| 自动流水日志 | 微服务网关提供跨组件访问自动打印流水日志的功能 |\n| Marker支持 | 普通服务和微服务网关提供监控日志、运营日志和审计日志的Marker |\n| url过滤 | 支持仅配置在url清单中的请求打印日志 |\n| 分类打印 | 支持不同类型日志打印到不同日志输出媒介（控制台、不同文件中） |',
  '四类日志区分：监控=异常信息，运营=交易业务属性，流水=端到端交易在各系统进出时间/执行状态，安全审计=安全事件分析；流水日志由微服务网关跨组件访问自动打印。'),

K('kb-u-016-010', '日志输出功能实现原理',
  [23], 'mechanism_process', 'keep', 'objective',
  '第23页“日志输出功能实现原理”：组件基本原理与MDC填充原理代码示例表。',
  '组件基本原理：通过ServletFilter将标准报文中的技术字段以及其他日志规范需要的字段填充到开源日志框架SLF4J的MDC中，通过定义不同的Marker来标记输出不同类型的日志信息，帮助应用更好地管理不同类型的日志；基于开源Log4j2的日志输出能力，借助配置pattern实现日志对象信息获取，从MDC中获取相关技术字段并打印到日志内容中。MDC填充原理：代码中调用MDC.put("流水号","12345")后，业务代码执行logger.info("登陆")、logger.info("转账")，最后调用MDC.remove("流水号")；配置pattern="%X{流水号} %msg"，最终打印出“12345 登陆”“12345 转账”。',
  '| 步骤 | 标准日志输出组件 | 业务代码 | 输出 |\n| --- | --- | --- | --- |\n| 1 | MDC.put("流水号","12345") | — | 将流水号写入MDC |\n| 2 | — | logger.info("登陆") / logger.info("转账") | 日志携带MDC字段 |\n| 3 | MDC.remove("流水号") | — | 清理MDC |\n| 4 | 配置pattern="%X{流水号} %msg" | — | 最终打印“12345 登陆”“12345 转账” |',
  '字段填充到SLF4J的MDC（不是直接写入日志文件）；通过不同Marker标记日志类型；基于Log4j2借助配置pattern从MDC取值；使用后需MDC.remove清理。'),

K('kb-u-016-011', '异步消息的四个特点',
  [28], 'principle_policy', 'keep', 'objective',
  '第28页“1.1 异步消息特点”：生产者/消息队列/消费者示意图与四个特点卡片。',
  '异步消息特点包括：①松耦合：生产者不需要感知消费者实例的情况，不需要通过服务发现机制去获得消费者服务实例的网络地址；②消息缓存：消息队列可以在消息被处理之前较长时间缓存消息；③发布订阅模式：实现一条消息被多个消费者处理；④流量削峰：流量高峰缓存消息，转为低流量长时间处理。',
  '| 特点 | 说明 |\n| --- | --- |\n| 松耦合 | 生产者不需要感知消费者实例的情况，不需要通过服务发现机制获得消费者服务实例的网络地址 |\n| 消息缓存 | 消息队列可以在消息被处理之前较长时间缓存消息 |\n| 发布订阅模式 | 实现一条消息被多个消费者处理 |\n| 流量削峰 | 流量高峰缓存消息，转为低流量长时间处理 |\n\n示意图：生产者→消息队列→多个消费者。',
  '松耦合指生产者不需要感知消费者实例及网络地址；发布订阅模式强调一条消息被多个消费者处理；流量削峰强调高峰缓存、低流量长时间处理；页面未把强一致事务列为异步消息特点。'),

K('kb-u-016-012', '行内常用消息队列与TDMQ基本功能',
  [29, 30], 'taxonomy_framework', 'keep', 'objective',
  '第29页“1.2 行内常用消息队列”产品场景表与TDMQ/消息中心说明；第30页“1.3 TDMQ介绍-基本功能”发布订阅说明及示意图。',
  '我行内使用的消息队列产品主要有三种：IBM WebSphere MQ用于现状系统使用；Kafka用于大数据领域、对日志进行收集处理；TDMQ为目标产品，用于新产品新场景以及进行信创、企架改造的产品使用。常见消息队列还有RabbitMQ、ActiveMQ、ZeroMQ、Pulsar等。TDMQ是我行采购的PAAS组件之一，是一种金融级可靠的消息队列服务，能够提供可靠的基于消息的异步通信机制，能够在分布式部署的不同应用（或同一应用的不同组件）之间实现基于消息的发布-订阅机制，将消息数据存储在可靠有效的Topic中，防止消息丢失；支持多进程同时读写，收发互不干扰，无需各应用或组件始终处于运行状态。鸿鹄平台基于TDMQ实现消息中心（产品名T-DDF、T-MSC），为行内各产品提供消息的可靠发送、消费等功能。TDMQ采用发布订阅的模式，支持生产者向单个或者多个订阅者异步投递消息的能力。',
  '| 消息队列产品 | 使用场景 |\n| --- | --- |\n| IBM WebSphere MQ | 现状系统使用 |\n| Kafka | 大数据领域、对日志进行收集处理 |\n| TDMQ | 目标产品，新产品新场景以及进行信创、企架改造的产品使用 |\n\nTDMQ基本功能示意：生产集群1/2/3→MQ服务端Topic A/B/C/D→消费集群（共享模式/独占模式/灾备模式）。',
  '行内三类产品分工：WebSphere MQ现状系统、Kafka大数据日志、TDMQ目标产品/信创与企架改造；消息中心（T-DDF、T-MSC）基于TDMQ实现；TDMQ支持发布-订阅、多进程同时读写、收发互不干扰。'),

K('kb-u-016-013', 'TDMQ Topic分区与消费模式',
  [31, 32], 'taxonomy_framework', 'keep', 'objective',
  '第31页“1.3 TDMQ介绍-topic分区”多分区主题示意图及分区说明（左侧编辑界面截图仅作示例）；第32页“1.3 TDMQ介绍-消费模式”三种消费方式列表与示意图。',
  'TDMQ支持多分区主题，页面以“3分区主题”为例展示Producer/Consumer→xxxTopic→xxxTopic-partition0/1/2的结构；页面说明：多分区可以隔离单个Topic的生产消费性能，但是无法保证顺序性。TDMQ消费方式支持三种：Exclusive（独占）、Failover、Share。',
  '| 项 | 内容 |\n| --- | --- |\n| Topic分区 | 支持多分区主题（示例为3分区主题）；多分区可隔离单个Topic的生产消费性能，但无法保证顺序性 |\n| 消费方式 | Exclusive（独占）、Failover、Share三种 |\n\n分区示意图：Producer与Consumer访问xxxTopic，Topic下分为xxxTopic-partition0、partition1、partition2。',
  'TDMQ多分区可以隔离单个Topic的生产消费性能，但无法保证顺序性；消费方式为Exclusive（独占）、Failover、Share三种，不包含Broadcast、RoundRobin。'),

K('kb-u-016-014', '消息中心简介与T-DDF/T-MSC组件',
  [37, 38], 'taxonomy_framework', 'keep', 'objective',
  '第37页“2.1 消息中心简介”统一消息服务能力列表；第38页“2.2 消息中心功能介绍”T-DDF与T-MSC组件功能表。',
  '消息中心组件基于TDMQ消息中间件，为应用提供统一的消息服务：在TDMQ基础上提供发布-订阅（一对多）消息传输模式；提供同步/事务/异步可靠落库/仅失败落库等多种消息发送方式；提供SDK及消息分发两种消息消费方式；提供TDMQ与IBMMQ消息互转功能；对状态异常的消息进行追踪管理。消息中心实现了异地消息传输、同城双活、异地灾备，满足金融场景高稳定性、高可靠性、高性能、高扩展性、可配置等需求。功能组件：①T-DDF：包含SDK与客户端服务。标准版SDK（dbsp-base-queue-client-sdk）使用前提为java8、Springboot(2.0.2-2.0.9)，功能为消息发送（普通不落库消息、事务消息、落库消息）和gzone/非单元化消息消费；信创轻量版SDK（dbsp-queue-infotec-client）使用前提为java8，功能为消息发送（普通不落库消息）和非单元化消息消费；客户端服务（dbsp-base-queue-client-service）使用前提为应用上云部署、消息落库，功能为落库消息补偿发送、消息记录表清理。②T-MSC包含消息转换（支持IBMMQ与TDMQ之间的应用消息通信，功能为IBMMQ转TDMQ、TDMQ转IBMMQ，适用于一方使用TDMQ、一方使用IBMMQ进行消息通信）、消息分发（支持单元化rzone消息消费，根据消息头获取目标单元号，通过联机服务调用将消息推送给指定单元的消费者；rzone消息消费在消息消费方为单元化部署且部署在rzone时必须通过消息分发消费消息）、运维管理（对发送、消费、转换、分发失败的消息提供运维管理，包括查询、补偿重发、监控告警；信创SDK不可使用发送/消费失败消息管理功能；发送失败仅适用于落库消息；消费失败应用需开启消费重试及消费失败落管理端开关）。',
  '| 组件 | 子项 | 使用前提/说明 | 功能 |\n| --- | --- | --- | --- |\n| T-DDF | 标准版SDK | java8、Springboot(2.0.2-2.0.9) | 消息发送（普通不落库消息、事务消息、落库消息）；gzone/非单元化消息消费 |\n| T-DDF | 信创轻量版SDK | java8 | 消息发送（普通不落库消息）；非单元化消息消费 |\n| T-DDF | 客户端服务 | 应用上云部署、消息落库 | 落库消息补偿发送；消息记录表清理 |\n| T-MSC | 消息转换 | 一方使用TDMQ、一方使用IBMMQ | IBMMQ转TDMQ、TDMQ转IBMMQ |\n| T-MSC | 消息分发 | rzone消息消费、消费方单元化部署且部署在rzone | 根据消息头获取目标单元号，通过联机服务调用推送给指定单元消费者 |\n| T-MSC | 运维管理 | 发送、消费、转换、分发失败的消息 | 查询、补偿重发、监控告警 |',
  '消息中心基于TDMQ；消息中心提供SDK及消息分发两种消息消费方式；T-DDF偏发送/消费SDK与客户端服务，T-MSC偏消息转换、消息分发、运维管理；rzone单元化消费必须走消息分发。'),

K('kb-u-016-015', '消息中心整体架构与消息通信链路',
  [39, 40], 'taxonomy_framework', 'keep', 'objective',
  '第39页“2.3 消息中心整体架构”架构图与四类分组说明；第40页“2.4 消息中心-消息通信链路”发送/消费链路图及rzone说明。',
  '消息中心整体架构包含四类：①消息生产：生产方、客户端服务（client server）；②消息消费：消费方、客户端服务（client server）；③运维管理：异常消息管理、消息分发配置管理、消息转换配置管理；④集中管理：消息分发、消息转换。架构图中的组件包括消息生产方（生产服务SDK、客户端代理服务）、消息消费方（消费服务被动HTTP、消费服务主动SDK、客户端代理服务）、集中管理（消息分发、消息转换、消息中心IBMMQ）、运维管理、旧线系统IBMMQ（通过Channel连接）以及基础设施TDSQL、TDMQ。消息通信链路：发送分为消息SDK方式发布（生产服务SDK直接发布到主题）和消息转换方式发布（旧线消息生产方→IBM MQ集群→Channel→IBM MQ集群→消息转换→主题）；消息经主题、订阅者后，消费分为消息分发方式消费（消息中心消息分发→TDSQL，通过HTTP送达消息消费服务）和消息SDK方式消费（消息消费服务SDK→业务数据库）；若消费方为单元化部署，且部署在rzone，则需使用消息分发方式。',
  '| 架构分组 | 包含内容 |\n| --- | --- |\n| 消息生产 | 生产方、客户端服务（client server） |\n| 消息消费 | 消费方、客户端服务（client server） |\n| 运维管理 | 异常消息管理、消息分发配置管理、消息转换配置管理 |\n| 集中管理 | 消息分发、消息转换 |\n\n| 链路环节 | 方式 | 说明 |\n| --- | --- | --- |\n| 发送 | 消息SDK方式发布 | 生产服务SDK→主题 |\n| 发送 | 消息转换方式发布 | 旧线消息生产方→IBM MQ集群→Channel→IBM MQ集群→消息转换→主题 |\n| 消费 | 消息分发方式消费 | 消息中心消息分发（TDSQL）→HTTP→消息消费服务 |\n| 消费 | 消息SDK方式消费 | 消息消费服务SDK→业务数据库 |\n\n补充：若消费方为单元化部署，且部署在rzone，则需使用消息分发方式。',
  '集中管理包含消息分发与消息转换（异常消息管理、消息转换配置管理、消息分发配置管理属于运维管理）；消费方式分为消息分发（HTTP）和消息SDK；rzone单元化部署必须使用消息分发方式。'),

K('kb-u-016-016', '消息中心SDK选择',
  [42], 'comparison', 'keep', 'objective',
  '第42页“2.6 消息中心SDK选择”：信创轻量版SDK与标准版SDK的条件、功能与包名对比（右下方截图不抽取）。',
  '为支持上云/非上云应用使用TDMQ，消息中心提供2版SDK供应用选择使用：①信创轻量版SDK：应用满足JDK1.8条件即可使用，仅提供基础的TDMQ消息收发功能；包名为dbsp-queue-infotec-client（纯Java）、dbsp-queue-infotec-client-spring（Spring架构）。②标准版SDK：应用满足JDK1.8、springboot2.0条件方可使用，通常为上云组件使用；该SDK依赖鸿鹄平台架构，遵循行内标准日志打印、标准报文头等规范；包名为dbsp-base-queue-client-sdk。',
  '| 版本 | 使用前提 | 功能与特点 | 包名 |\n| --- | --- | --- | --- |\n| 信创轻量版SDK | 应用满足JDK1.8条件即可使用 | 仅提供基础的TDMQ消息收发功能 | dbsp-queue-infotec-client（纯Java）、dbsp-queue-infotec-client-spring（Spring架构） |\n| 标准版SDK | 应用满足JDK1.8、springboot2.0条件方可使用 | 通常为上云组件使用；依赖鸿鹄平台架构，遵循行内标准日志打印、标准报文头等规范 | dbsp-base-queue-client-sdk |',
  '信创轻量版只需JDK1.8、仅提供基础TDMQ消息收发；标准版需JDK1.8+SpringBoot2.0、依赖鸿鹄平台架构；不要把两版SDK的包名和依赖条件混淆。'),

K('kb-u-016-017', 'TDMQ与消息中心使用要点',
  [44, 45], 'principle_policy', 'keep', 'objective',
  '第44页“3.1 通用注意事项-TDMQ”资源要点；第45页“3.1 通用注意事项-消息中心”使用要点。',
  'TDMQ资源要点：①消息大小限制：字符串消息最大（或者压缩后）不超过5M、字节消息不超过3.5M；生产环境下，单TDMQ主题分区最大堆积容量上限200G。②TDMQ消息保障不丢失，但不保障不重复，消费方需自行实现消息幂等。③消费方首次启动服务时会将消费者订阅注册至TDMQ集群，此前TDMQ主题内已存在的消息将无法被消费到；应保障订阅名存在后，再向TDMQ主题发送消息，防止消息丢失。④TDMQ订阅一旦注册将一直存在，不会随服务停止而下线删除，当服务停止时消息将堆积在订阅中；若订阅/主题等废弃不再使用，需在批次安装手册汇总添加订阅/主题删除操作，由应用系统人员在应用下线TDMQ相关服务、消息转换/分发配置后执行删除操作，防止消息堆积。⑤申请TDMQ topic前需参考以下原则对topic进行拆分分类：针对不同类别、不同优先级的消息，应用所使用TDMQ topic应当进行分类区分，避免不同类别、不同优先级的消息混用同一个topic（如动账推送、切日切夜等不同种类的消息不可使用同一主题）；多系统使用同一topic时，topic归属方应对消息量、消息消费能力进行评估，避免消息激增时消息处理不及时引起异常，当消息量较大或消息处理耗时要求高时，应对topic进行拆分或者增强消费能力。⑥生产环境TDMQ为双活部署，应用访问TDMQ时应当注意以双AZ域名方式配置TDMQ目标访问地址。消息中心使用要点：①原则上，应用必需通过消息中心SDK访问TDMQ集群，不可直接使用TDMQ原生SDK访问TDMQ。②应用涉及使用消息中心标准版SDK时：若消息落库，则应用需额外独立部署一个消息中心提供的客户端服务以进行数据清理及消息重发。③应用涉及使用消息分发时：若涉及Rzone分发，请在任务下达前提前联系消息中心，登记投产批次及产品编码；原则上非Rzone、Rzone应用消费，需直接使用消息SDK消费，不应使用消息分发。④应用涉及使用消息转换时：消息转换仅支持协议转换，报文内容透传，即不会对报文内容和编码作任何改动；若IBMMQ报文大于4MB，请联系消息中心使用大报文专用IBMMQ集群。⑤对接注意事项：若应用涉及使用消息转换、消息分发，请在任务排期前与消息中心进行对接，登记批次及交易量，消息中心将根据交易量评估资源满足情况，若现有资源无法满足将涉及新增资源。',
  '| 领域 | 要点 |\n| --- | --- |\n| TDMQ消息大小 | 字符串消息最大（或压缩后）不超过5M；字节消息不超过3.5M |\n| TDMQ容量 | 生产环境下单TDMQ主题分区最大堆积容量上限200G |\n| 可靠性与幂等 | 消息保障不丢失，但不保障不重复，消费方需自行实现消息幂等 |\n| 订阅注册 | 消费方首次启动服务时注册订阅，此前主题内已存在消息无法被消费；应先保障订阅名存在再发送消息 |\n| 订阅生命周期 | 订阅注册后一直存在，不随服务停止删除；废弃需按流程删除并防止消息堆积 |\n| Topic拆分 | 不同类别、不同优先级消息分类区分；多系统共用topic需评估消息量与消费能力 |\n| 双活配置 | 生产环境TDMQ为双活部署，以双AZ域名方式配置目标访问地址 |\n| 消息中心SDK要求 | 应用必需通过消息中心SDK访问TDMQ集群，不可直接使用TDMQ原生SDK |\n| 客户端服务 | 使用标准版SDK且消息落库时，需额外独立部署消息中心客户端服务进行数据清理及消息重发 |\n| 消息分发 | Rzone分发需提前联系消息中心登记投产批次及产品编码；非Rzone、Rzone应用消费应直接使用消息SDK消费 |\n| 消息转换 | 仅支持协议转换，报文内容透传，不改变报文内容和编码；IBMMQ报文大于4MB需使用大报文专用IBMMQ集群 |',
  'TDMQ消息保障不丢失但不保障不重复、不保顺序；应用必须通过消息中心SDK访问TDMQ，不可直接使用TDMQ原生SDK；消息转换只做协议转换；IBMMQ报文大于4MB使用大报文专用集群；Rzone消费原则上不用消息分发。'),

K('kb-u-016-018', '消息顺序性与重复消息处理',
  [46, 47], 'mechanism_process', 'keep', 'objective',
  '第46页“3.2 注意事项-消息顺序性-消息顺序发送”三个关键点；第47页“3.3 注意事项-重复消息”幂等要求与生产端/消费端重复原因。',
  '消息顺序性：应用在实现顺序消费时，需关注三个关键点：①消息顺序发送：多线程发送的消息无法保证有序性，因此需要业务方在发送消息时，针对同一个业务编号的消息需保证在一个线程内顺序发送，并关闭批量发送开关，在上一个消息发送成功后再进行下一个消息的发送（一个线程，同步发送）；②消息顺序存储：当需保障同一主题内消息顺序时，请注意申请TDMQ资源分区为1；③消息顺序消费（不能返回消息失败）：消费者应当使用Exclusive或Failover实现消费有序。请注意，消息转换、消息分发服务内交易为多节点并发模式运行，不支持顺序消息；若应用需保障消息顺序，需双方均使用TDMQ、且使用SDK发送/消费消息。重复消息：消息不丢，不保证不重，建议最终消费方满足幂等性，当消息重复到达时能够正确处理。生产端重复原因：生产者生产消息时，由于网络问题导致客户端看到生产超时，但实际消息已经成功投递到pulsar的topic中，这时客户端重试消息生产就会导致消息重复。消费端重复原因：①客户端调用unack接口后，服务端重推消息到客户端；②消费超过ack timeout，还未ack，消息重新投递到客户端；③消费者下线，在途消息重推；④服务端broker宕机、升级或重启。',
  '| 顺序性关键点 | 要求 |\n| --- | --- |\n| 消息顺序发送 | 针对同一业务编号的消息保证在一个线程内顺序发送，关闭批量发送开关；上一个消息发送成功后再发送下一个（一个线程，同步发送） |\n| 消息顺序存储 | 需保障同一主题内消息顺序时，申请TDMQ资源分区为1 |\n| 消息顺序消费 | 消费者应使用Exclusive或Failover实现消费有序（不能返回消息失败） |\n\n补充：消息转换、消息分发服务内交易为多节点并发模式运行，不支持顺序消息；若需保障消息顺序，需双方均使用TDMQ且使用SDK发送/消费消息。\n\n| 重复来源 | 原因 |\n| --- | --- |\n| 生产端 | 网络问题导致客户端看到生产超时，但消息已成功投递到pulsar的topic中，客户端重试消息生产导致重复 |\n| 消费端 | 客户端调用unack接口后服务端重推；消费超过ack timeout未ack重新投递；消费者下线在途消息重推；服务端broker宕机、升级或重启 |\n\n原则：消息不丢，不保证不重，建议最终消费方满足幂等性。',
  '顺序发送需单线程同步发送并关闭批量发送开关；顺序存储需TDMQ资源分区为1；顺序消费使用Exclusive或Failover；消息转换/消息分发不支持顺序消息；消息不丢不保证不重，最终消费方需满足幂等性。'),

K('kb-u-016-019', 'Hadoop生态与HDFS',
  [50, 51], 'taxonomy_framework', 'keep', 'objective',
  '第50页“Hadoop简介”三组件定位与四大特点表；第51页“HDFS简介”定义、特性及NameNode/DataNode架构图。',
  'Hadoop生态：HDFS作为分布式文件存储系统，处在生态圈的底层与核心地位，主要解决海量数据存储；MapReduce是一种可用于数据处理的编程模型，用于处理和生成大数据集，将大数据问题分解为多个小任务，并在集群上并行处理；Hadoop YARN作为分布式通用的集群资源管理系统和任务调度平台，支撑各种计算引擎运行，为上层应用提供统一的资源管理和调度。Hadoop特点：高扩展性（scalability）：Hadoop是在可用的计算机集群间分配数据并完成计算任务的，这些集群可以方便灵活的方式扩展到数千个节点；成本低（Economical）：允许通过部署普通廉价的机器组成集群来处理大数据，以至于成本很低，看重的是集群整体能力；效率高（Efficiency）：通过并发数据，Hadoop可以在节点之间动态并行的移动数据，使得速度非常快；高可靠性（Reliability）：能自动维护数据的多份复制，并且在任务失败后能自动地重新部署（redeploy）计算任务。HDFS（Hadoop Distributed File System）意为Hadoop分布式文件系统，是Apache Hadoop核心组件之一，作为大数据生态圈最底层的分布式存储服务而存在；HDFS主要是解决大数据如何存储的问题；分布式意味着HDFS是横跨在多台计算机上的存储系统；HDFS是一种能够在普通硬件上运行的分布式文件系统，高度容错，适合于具有大数据集的应用程序，非常适于存储大型数据（如TB和PB）；HDFS使用多台计算机存储文件，提供统一的访问接口，像是访问一个普通文件系统一样使用分布式文件系统。HDFS架构：HDFS Client与NameNode交互，NameNode管理多个DataNode，每个DataNode对应Local Disk。',
  '| Hadoop组件 | 定位与作用 |\n| --- | --- |\n| HDFS | 分布式文件存储系统，处在生态圈底层与核心地位，主要解决海量数据存储 |\n| MapReduce | 可用于数据处理的编程模型，处理和生成大数据集，将大数据问题分解为多个小任务并在集群上并行处理 |\n| YARN | 分布式通用的集群资源管理系统和任务调度平台，支撑各种计算引擎运行，提供统一资源管理和调度 |\n\n| Hadoop特点 | 说明 |\n| --- | --- |\n| 高扩展性（scalability） | 在可用计算机集群间分配数据并完成计算任务，可方便灵活扩展到数千个节点 |\n| 成本低（Economical） | 允许部署普通廉价机器组成集群处理大数据，看重集群整体能力 |\n| 效率高（Efficiency） | 通过并发数据，在节点之间动态并行移动数据，速度非常快 |\n| 高可靠性（Reliability） | 自动维护数据多份复制，任务失败后能自动重新部署（redeploy）计算任务 |\n\nHDFS架构示意：HDFS Client→NameNode→多个DataNode→各自的Local Disk。',
  'HDFS负责存储、MapReduce负责计算、YARN负责资源管理与任务调度；HDFS由Client访问NameNode，NameNode管理多个DataNode及本地磁盘；Hadoop特点为高扩展性、成本低、效率高、高可靠性。'),

K('kb-u-016-020', 'MapReduce思想、特点与局限',
  [52, 53], 'comparison', 'keep', 'objective',
  '第52页“MapReduce概论”分而治之思想与Map/Reduce两阶段；第53页“MapReduce特点和局限性”四特点与两局限。',
  'MapReduce的思想核心是“先分再合，分而治之”。所谓“分而治之”就是把一个复杂的问题，按照一定的“分解”方法分为等价的规模较小的若干部分，然后逐个解决，分别找出各部分的结果，然后把各部分的结果组成整个问题的最终结果。这种思想来源于日常生活与工作时的经验，即使是发布过论文实现分布式计算的谷歌也只是实现了这种思想，而不是自己原创。Map表示第一阶段，负责“拆分”：即把复杂的任务分解为若干个“简单的子任务”来并行处理；可以进行拆分的前提是这些小任务可以并行计算，彼此间几乎没有依赖关系。Reduce表示第二阶段，负责“合并”：即对map阶段的结果进行全局汇总。这两个阶段合起来正是MapReduce思想的体现。特点：易于编程（MapReduce框架提供了用于二次开发的接口，简单地实现一些接口就可以完成一个分布式程序；任务计算交给计算框架去处理，将分布式程序部署到hadoop集群上运行，集群节点可以扩展到成百上千个等）；良好的扩展性（当计算机资源不能得到满足的时候，可以通过增加机器来扩展它的计算能力；基于MapReduce的分布式计算的特点可以随节点数目增长保持近似于线性的增长，这个特点是MapReduce处理海量数据的关键，通过将计算节点增至几百或者几千可以很容易地处理数百TB甚至PB级别的离线数据）；高容错性（Hadoop集群是分布式搭建和部署，任何单一机器节点宕机了，它可以把上面的计算任务转移到另一个节点上运行，不影响整个作业任务的完成，过程完全是由Hadoop内部完成的）；适合海量数据的离线处理（可以处理GB、TB和PB级别的数据量）。局限性：实时计算性能差（MapReduce主要应用于离线作业，无法做到秒级或者是亚秒级的数据响应）；不能进行流式计算（流式计算特点是数据源源不断地计算，并且数据是动态的；而MapReduce作为一个离线计算框架，主要是针对静态数据集，数据是不能动态变化的）。',
  '| 阶段/特征 | 说明 |\n| --- | --- |\n| Map阶段 | 负责“拆分”，把复杂任务分解为若干简单子任务并行处理；前提是子任务可并行计算、彼此间几乎没有依赖关系 |\n| Reduce阶段 | 负责“合并”，对map阶段的结果进行全局汇总 |\n| 特点 | 易于编程、良好的扩展性、高容错性、适合海量数据的离线处理（GB/TB/PB） |\n| 局限性 | 实时计算性能差（无法做到秒级或亚秒级响应）；不能进行流式计算（针对静态数据集） |',
  'Map负责拆分、Reduce负责合并；拆分前提是子任务可并行且几乎无依赖；MapReduce适合海量数据离线处理，不适合实时计算和流式计算。'),

K('kb-u-016-021', 'YARN概论与三大组件',
  [54], 'taxonomy_framework', 'keep', 'objective',
  '第54页“YARN 概论”：YARN定义、架构示意图及ResourceManager/NodeManager/ApplicationMaster三大组件说明。',
  'Apache Hadoop YARN（Yet Another Resource Negotiator，另一种资源协调者）是一种新的Hadoop资源管理器。YARN是一个通用资源管理系统和调度平台，可为上层应用提供统一的资源管理和调度。它的引入为集群在利用率、资源统一管理和数据共享等方面带来了巨大好处。YARN的三大组件：①ResourceManager（RM）：YARN集群中的主角色，决定系统中所有应用程序之间资源分配的最终权限，即最终仲裁者；接收用户的作业提交，并通过NM分配、管理各个机器上的计算资源。②NodeManager（NM）：YARN中的从角色，一台机器上一个，负责管理本机上的计算资源；根据RM命令，启动Container容器、监视容器的资源使用情况，并且向RM主角色汇报资源使用情况。③ApplicationMaster（AM）：用户提交的每个应用程序均包含一个AM；应用程序内的“老大”，负责程序内部各阶段的资源申请，监督程序的执行情况。',
  '| 组件 | 角色与职责 |\n| --- | --- |\n| ResourceManager（RM） | YARN集群中的主角色，决定系统中所有应用程序之间资源分配的最终权限（最终仲裁者）；接收用户作业提交，并通过NM分配、管理各个机器上的计算资源 |\n| NodeManager（NM） | YARN中的从角色，一台机器上一个，负责管理本机上的计算资源；根据RM命令启动Container容器、监视容器资源使用情况并向RM汇报 |\n| ApplicationMaster（AM） | 用户提交的每个应用程序均包含一个AM；应用程序内的“老大”，负责程序内部各阶段资源申请，监督程序执行情况 |',
  'RM是主角色/最终仲裁者；NM是每台机器一个的从角色；每个应用程序都有一个AM；不要把NodeManager和ResourceManager的职责混淆。'),

K('kb-u-016-022', 'Hive定义、特点与局限',
  [56, 57], 'comparison', 'keep', 'objective',
  '第56页“Hive介绍”起源与MySQL→Hadoop→Hive演进；第57页“Hive介绍”是什么/不是什么、优势与劣势及版本事务支持说明。',
  'Hive是Facebook开发的，构建于Hadoop集群之上的数据仓库应用；2008年Facebook将Hive项目贡献给Apache，成为开源项目。Hive是什么：Hive是基于Hadoop的一个数据仓库工具，用来进行数据提取、转化、加载，这是一种可以存储、查询和分析存储在Hadoop中的大规模数据的机制；Hive数据仓库工具能将结构化的数据文件映射为一张数据库表，并提供SQL查询功能，能将SQL语句转变成MapReduce/Spark任务来执行；Hive最适合于数据仓库应用程序（数据仓库程序不需要实时响应查询，不需要记录级别的插入、更新和删除；使用该应用程序进行相关的静态数据分析，不需要快速响应给出结果，而且数据本身不会频繁变化）；Hive本质：将HSQL转化成Mapreduce程序。Hive不是什么：不是关系型数据库；不用于联机事务处理；不支持实时查询和行级更新。优势：易使用、高容错、易扩展；劣势：查询延时较大、对事务的支持较弱。版本说明：Hive2.x版本仅支持insert，3.x版本支持完整的CRUD但无法支持复杂事务，4.x版本支持begin/commit语句，对事务的支持逐渐完善。',
  '| 类别 | 内容 |\n| --- | --- |\n| Hive是什么 | 基于Hadoop的数据仓库工具，用于数据提取、转化、加载；将结构化数据文件映射为数据库表并提供SQL查询，将SQL语句转变成MapReduce/Spark任务执行；本质是将HSQL转化成MapReduce程序 |\n| Hive不是什么 | 不是关系型数据库；不用于联机事务处理；不支持实时查询和行级更新 |\n| 优势 | 易使用、高容错、易扩展 |\n| 劣势 | 查询延时较大、对事务的支持较弱 |\n| 演进 | 数据量达到TB级时MySQL等传统OLTP数据库难以胜任；Hadoop解决大规模数据存储与统计分析但MapReduce对普通分析人员过于复杂繁琐；Hive提供类似SQL语法的HQL接口并自动将HQL翻译为MR作业 |',
  'Hive是数据仓库工具而非关系型数据库；不用于联机事务处理，不支持实时查询和行级更新；本质是将HSQL转化为MapReduce程序；优势易使用/高容错/易扩展，劣势查询延时大/事务支持弱。'),

K('kb-u-016-023', 'Hive架构与元数据表',
  [58, 59], 'taxonomy_framework', 'keep', 'objective',
  '第58页“Hive架构”四大模块说明与执行流程；第59页“Hive 基本定义”元数据表、说明与关联键列表。',
  'Hive主要由以下四个模块组成：①用户接口模块：用来实现对Hive的访问，有CLI、JDBC等；CLI（Command Line Interface）即命令行操作，类似sql；通过jdbc/odbc进行连接，一般Hive连接：jdbc:hive2://(hive所在节点的主机名):10000。②thrift server：即跨语言服务层，它将其他语言（java、c、python）转化为Hive可识别的语言，可以让不同的编程语言调用Hive的接口；其中Hive提供的Thrift接口可以让用户通过JDBC连接发送HiveQL请求到thrift接口，然后交由Driver，最后Thrift将执行结果返回客户端。③Driver：Hive执行的核心流程：解释器将HQL语句转化为抽象的语法树（提取关键字）；编译器将抽象语法树编译成mapreduce任务；优化器对编译结果进行优化（任务的合并）；执行器最后由Executor执行器进行执行。④Meta Store：Hive元数据可以存储在mysql中；默认元数据存储在一个自带的关系型数据库derby，但因为单用户企业不适用；Hive元数据的储存内容为表数据的字段信息（字段名、字段类型、字段顺序）、表名信息表、以及和hdfs目录对应的关系。Hive基本定义（元数据表）：DBS（元数据库信息，存放HDFS路径信息，关联键DB_ID）；TBLS（所有hive表的基本信息，关联键TBL_ID,SD_ID,DB_ID）；TABLE_PARAM（表级属性，如是否外部表、表注释等，关联键TBL_ID）；COLUMNS_V2（Hive表字段信息（字段注释、字段名、字段类型、字段序号），关联键CD_ID）；SDS（所有hive表、表分区所对应的hdfs数据目录和数据格式，关联键SD_ID,SERDE_ID）；SERDES（Hive表的序列化类型，关联键SERDE_ID）；SERDE_PARAM（序列化反序列化信息，如行分隔符、列分隔符、NULL的表示字符等，关联键SERDE_ID）；PARTITIONS（Hive表分区信息，关联键PART_ID,SD_ID,TBL_ID）；PARTITION_KEYS（Hive分区表分区键，关联键TBL_ID）；PARTITION_KEY_VALS（Hive表分区名（键值），关联键PART_ID）；SEQUENCE_TABLE（保存Hive对象的下一个可用ID，包括数据库、表、字段、分区等对象的下一个ID，默认ID每次+5，关联键SEQUENCE_NAME,NEXT_VAL）。',
  '| 模块 | 职责 |\n| --- | --- |\n| 用户接口模块 | 实现对Hive的访问，有CLI、JDBC等；CLI为命令行操作，类似sql；通过jdbc/odbc连接，一般Hive连接：jdbc:hive2://(hive所在节点的主机名):10000 |\n| thrift server | 跨语言服务层，将java、c、python等语言转化为Hive可识别语言；提供Thrift接口，用户通过JDBC连接发送HiveQL请求到thrift接口，交由Driver，最后Thrift将结果返回客户端 |\n| Driver | Hive执行的核心流程：解释器将HQL转化为抽象语法树（提取关键字）；编译器将抽象语法树编译成mapreduce任务；优化器优化编译结果（任务合并）；执行器由Executor执行 |\n| Meta Store | Hive元数据可存储在mysql中；默认存储在自带关系型数据库derby（单用户企业不适用）；存储表字段信息（字段名、字段类型、字段顺序）、表名信息表及与hdfs目录对应的关系 |\n\n| 元数据表 | 说明 | 关联键 |\n| --- | --- | --- |\n| DBS | 元数据库信息，存放HDFS路径信息 | DB_ID |\n| TBLS | 所有hive表的基本信息 | TBL_ID,SD_ID,DB_ID |\n| TABLE_PARAM | 表级属性，如是否外部表、表注释等 | TBL_ID |\n| COLUMNS_V2 | Hive表字段信息（字段注释、字段名、字段类型、字段序号） | CD_ID |\n| SDS | 所有hive表、表分区所对应的hdfs数据目录和数据格式 | SD_ID,SERDE_ID |\n| SERDES | Hive表的序列化类型 | SERDE_ID |\n| SERDE_PARAM | 序列化反序列化信息，如行分隔符、列分隔符、NULL的表示字符等 | SERDE_ID |\n| PARTITIONS | Hive表分区信息 | PART_ID,SD_ID,TBL_ID |\n| PARTITION_KEYS | Hive分区表分区键 | TBL_ID |\n| PARTITION_KEY_VALS | Hive表分区名（键值） | PART_ID |\n| SEQUENCE_TABLE | 保存Hive对象的下一个可用ID，包括数据库、表、字段、分区等对象的下一个ID，默认ID每次+5 | SEQUENCE_NAME,NEXT_VAL |',
  'Hive四模块为用户接口模块、thrift server、Driver、Meta Store；Driver包含解释器、编译器、优化器、执行器；元数据默认存放derby、企业常用MySQL；DBS存放HDFS路径信息，COLUMNS_V2存放表字段信息，SEQUENCE_TABLE保存下一个可用ID且默认每次+5。'),

K('kb-u-016-024', 'Spark简介、特点与模块',
  [60, 61], 'concept_definition', 'keep', 'objective',
  '第60页“Spark简介”定义与四大特点；第61页“Spark简介”五大模块组成与功能说明。',
  'Spark是一种基于内存的快速、通用、可扩展的大数据分析计算引擎。Spark特点：速度快（Spark实现了高效的DAG执行引擎，能够通过内存计算高效地处理数据流）；易用性（Spark编程支持Java、Python、Scala及R语言，并且还拥有多种算子，并支持交互式的Shell操作，开发人员可以方便地在Shell客户端中使用Spark）；通用性（Spark提供了统一的解决方案，适用于批处理、交互式查询（SparkSQL）、实时流处理（SparkStreaming）以及流批一体应用，减少大数据开发需要维护的人力成本和部署平台的物力成本）；兼容性（Spark可以运行在YARN模式、Standalone独立模式或Cloud中，并且还可以访问各种数据源，包括本地文件系统、HDFS、Hbase、Hive、Iceberg/Hudi等）。模块组成：整个Spark框架模块包含Spark Core、Spark SQL、Spark Streaming、Spark MLlib、Spark GraphX，后四个能力都是建立在核心引擎Spark Core之上。Spark Core：Spark的核心，Spark核心功能均由Spark Core模块提供，是Spark运行的基础；Spark Core以弹性分布式数据集（RDD）为数据抽象，提供Java、Scala、Python、R语言的API，可以编程进行海量离线数据批处理计算。Spark SQL：Spark用来操作结构化数据的组件，支持以SQL语言对数据进行处理。Spark Streaming：Spark平台上针对实时数据进行流式计算的组件，提供丰富的处理数据流的API。MLlib：内置了大量的机器学习库和API算法等，方便用户以分布式计算的模式进行机器学习计算。GraphX：提供了大量的图计算API，方便用户以分布式计算的模式进行图计算。',
  '| 模块 | 功能 |\n| --- | --- |\n| Spark Core | Spark的核心与运行基础；以弹性分布式数据集（RDD）为数据抽象，提供Java、Scala、Python、R语言API，可进行海量离线数据批处理计算 |\n| Spark SQL | 用来操作结构化数据的组件，支持以SQL语言对数据进行处理 |\n| Spark Streaming | 针对实时数据进行流式计算的组件，提供丰富的处理数据流的API |\n| Spark MLlib | 内置大量机器学习库和API算法，方便以分布式计算模式进行机器学习计算 |\n| Spark GraphX | 提供大量图计算API，方便以分布式计算模式进行图计算 |\n\n架构关系：Spark SQL、Spark Streaming、Spark MLlib、Spark GraphX建立在Spark Core之上。',
  'Spark是基于内存的大数据分析计算引擎，不是流处理专用框架；Spark Core以RDD为数据抽象；Spark SQL处理结构化数据，Spark Streaming处理实时流数据，MLlib机器学习，GraphX图计算；后四个模块建立在Spark Core之上。'),

K('kb-u-016-025', 'Spark核心角色Driver与Executor',
  [62, 63], 'mechanism_process', 'keep', 'objective',
  '第62页“Spark系统架构”Driver职责与架构图；第63页“Spark系统架构”Executor定义、容错与两个核心功能。',
  'Spark框架的两个核心角色：Driver和Executor。Driver：Spark驱动器节点，用于执行Spark任务中的main方法，负责实际代码的执行工作。Driver在Spark作业执行时主要负责：将用户程序转化为作业（job）；在Executor之间调度任务（task）；跟踪Executor的执行情况；通过UI展示查询运行情况。Executor：Spark Executor是集群中工作节点（Worker）中的一个JVM进程，负责在Spark作业中运行具体任务（Task），任务彼此之间相互独立；Spark应用启动时，Executor节点被同时启动，并且始终伴随着整个Spark应用的生命周期而存在；如果有Executor节点发生了故障或崩溃，Spark应用也可以继续执行，会将出错节点上的任务调度到其他Executor节点上继续运行。Executor有两个核心功能：负责运行组成Spark应用的任务，并将结果返回给驱动器进程；它们通过自身的块管理器（Block Manager）为用户程序中要求缓存的RDD提供内存式存储；RDD是直接缓存在Executor进程内的，因此任务可以在运行时充分利用缓存数据加速运算。',
  '| 角色 | 职责与特点 |\n| --- | --- |\n| Driver | Spark驱动器节点，执行Spark任务中的main方法，负责实际代码执行；将用户程序转化为作业（job）、在Executor之间调度任务（task）、跟踪Executor执行情况、通过UI展示查询运行情况 |\n| Executor | 集群中工作节点（Worker）中的一个JVM进程，负责运行具体任务（Task），任务彼此独立；随Spark应用启动并伴随整个生命周期；Executor故障时可将出错节点任务调度到其他Executor继续运行；核心功能：运行任务并返回结果给Driver；通过块管理器（Block Manager）为要求缓存的RDD提供内存式存储 |',
  'Driver执行main方法并负责作业转换、任务调度与状态跟踪；Executor是Worker中的JVM进程，任务独立且可容错迁移；RDD通过Executor的Block Manager缓存。'),

K('kb-u-016-026', 'Spark on YARN运行模式',
  [64], 'comparison', 'keep', 'objective',
  '第64页“Spark系统架构”Spark on YARN的Client/Cluster模式说明、角色分布及示意图。',
  'Spark中的各个角色运行在YARN的容器内部，并组成Spark集群环境。Spark On YARN有两种运行模式，一种是Cluster模式，一种是Client模式。两种模式的差别是Driver运行的位置。Client模式将用于监控和调度的Driver运行在客户端进程中，比如Driver运行在spark-submit程序的进程中，一般用于测试。Cluster模式将用于监控和调度的Driver运行在YARN容器内部，和ApplicationMaster在同一个容器内，一般应用于实际生产环境；也就是让Spark计算任务运行在YARN容器内，资源管理交由YARN的ResourceManager和NodeManager来代替。Yarn模式下的角色分布：Master由YARN的ResourceManager担任；Worker由YARN的NodeManager担任；Driver运行在YARN容器内或提交任务的客户端进程中；Executor运行在YARN提供的容器内。',
  '| 模式 | Driver运行位置 | 适用场景 |\n| --- | --- | --- |\n| Client模式 | 运行在客户端进程中，比如spark-submit程序的进程 | 一般用于测试 |\n| Cluster模式 | 运行在YARN容器内部，和ApplicationMaster在同一个容器内 | 一般应用于实际生产环境 |\n\n| YARN模式角色 | 对应组件 |\n| --- | --- |\n| Master | YARN的ResourceManager |\n| Worker | YARN的NodeManager |\n| Driver | 运行在YARN容器内或提交任务的客户端进程中 |\n| Executor | 运行在YARN提供的容器内 |',
  'Client与Cluster的根本差别是Driver运行的位置；Client模式Driver在客户端进程、一般用于测试；Cluster模式Driver在YARN容器内与ApplicationMaster同容器、一般用于生产；Yarn模式下Master由ResourceManager担任、Worker由NodeManager担任。'),

K('kb-u-016-027', 'Kafka简介与核心生态角色',
  [67, 68], 'concept_definition', 'keep', 'objective',
  '第67页“Kafka简介”定义、起源、两个作用；第68页“Kafka简介”两类应用与Producers/Connectors/Stream Processors/Consumers说明及示意图。',
  'Kafka是分布式发布-订阅消息系统，最初由LinkedIn公司开发，之后成为Apache项目的一部分。Kafka是一个分布式的，可划分的，冗余备份的持久性的日志服务，主要用于处理活跃的流式数据。大数据系统是由各个子系统组成，数据需要在各个子系统中高性能、低延迟的不停流转。传统的企业消息系统并不是非常适合大规模的数据处理。为了同时解决在线应用（消息）和离线应用（数据文件、日志），Kafka应运而生。Kafka可以起到两个作用：降低系统组网复杂度；降低编程复杂度，各个子系统无需相互协商接口，而是由Kafka承担高速数据总线的作用。Kafka主要用于2大类应用：构建实时的流数据管道，可靠地获取系统和应用程序之间的数据；构建实时流的应用程序，对数据流进行转换或反应。核心生态角色：Producers（应用程序将消息数据放入到Kafka集群中）；Connectors（Kafka的连接器将数据库中的数据导入到Kafka，同时将Kafka的数据导出到数据库中）；Stream Processors（流处理器从Kafka中拉取数据，同时将数据写入到Kafka中）；Consumers（应用程序将消息数据从Kafka集群中拉取出来）。',
  '| 角色 | 职责 |\n| --- | --- |\n| Producers | 应用程序将消息数据放入到Kafka集群中 |\n| Connectors | Kafka的连接器将数据库中的数据导入到Kafka，同时将Kafka的数据导出到数据库中 |\n| Stream Processors | 流处理器从Kafka中拉取数据，同时将数据写入到Kafka中 |\n| Consumers | 应用程序将消息数据从Kafka集群中拉取出来 |\n\nKafka集群示意：Producers、Connectors、Stream Processors、Consumers围绕Kafka Cluster协作。',
  'Kafka最初由LinkedIn开发，后成为Apache项目；主要处理活跃的流式数据；起到降低组网复杂度与降低编程复杂度（承担高速数据总线作用）两个作用；Stream Processors从Kafka拉取数据并写回Kafka。'),

K('kb-u-016-028', 'Kafka术语定义',
  [69], 'taxonomy_framework', 'keep', 'objective',
  '第69页“Kafka术语定义”表：Topic、Partition、Producer、Consumer、Consumer Group、副本机制、Leader、Follower、offset定义。',
  'Kafka术语：Topic（消息通过主题来分类）；Partition（分区，主题可以细分为分区，一个主题可以有多个分区，但一个分区只属于一个主题）；Producer（消息生产者，就是向kafka broker发消息的客户端）；Consumer（消费者，处理生产者构造的信息，从broker中拉取需要处理的信息）；Consumer Group（CG，由多个consumer组成，消费者组内每个消费者负责消费不同分区的数据，一个分区只能被同组的一个消费者消费，消费者组之间互不影响）；副本机制（保证集群中的某个节点发生故障时，该节点上的partition数据不丢失，且kafka仍能够继续工作，kafka提供了副本机制；一个topic的每个分区都有若干个副本，一个leader和若干个follower）；Leader（生产者发送数据的对象，以及消费者消费数据的对象都是leader）；Follower（实时从leader中同步数据，保持和leader数据的同步；leader发生故障时，某个follower会成为新的leader）；offset（分区中的每一条消息都会被分配一个连续的id值，该值用于唯一标识分区中的每一条消息）。',
  '| 术语 | 定义 |\n| --- | --- |\n| Topic | 消息通过主题来分类 |\n| Partition | 分区，主题可以细分为分区，一个主题可以有多个分区，但一个分区只属于一个主题 |\n| Producer | 消息生产者，向kafka broker发消息的客户端 |\n| Consumer | 消费者，处理生产者构造的信息，从broker中拉取需要处理的信息 |\n| Consumer Group（CG） | 由多个consumer组成；组内每个消费者负责消费不同分区的数据；一个分区只能被同组的一个消费者消费；消费者组之间互不影响 |\n| 副本机制 | 节点故障时该节点partition数据不丢失且kafka仍能继续工作；一个topic的每个分区都有若干个副本，一个leader和若干个follower |\n| Leader | 生产者发送数据和消费者消费数据的对象 |\n| Follower | 实时从leader同步数据；leader故障时某个follower成为新的leader |\n| offset | 分区中的每一条消息被分配一个连续的id值，用于唯一标识分区中的每一条消息 |',
  '一个分区只属于一个主题；一个分区只能被同组的一个消费者消费；消费者组之间互不影响；Leader负责读写、Follower实时同步；offset是分区内连续id，唯一标识每条消息。'),

K('kb-u-016-029', 'Kafka分区写入策略',
  [70], 'mechanism_process', 'keep', 'objective',
  '第70页“Kafka生产者和消费者”：分区原因与五种分区策略列表。',
  '生产者写入消息到topic，Kafka将依据不同的策略将数据分配到不同的分区中。分区的原因：①方便在集群中扩展，每个Partition可以通过调整以适应它所在的机器，而一个topic又可以有多个Partition组成，因此整个集群就可以适应任意大小的数据；②可以提高并发，因为可以以Partition为单位进行读写。生产者中主要分为如下5种分区策略：指定分区（与写入策略无关）：若Producer在发送消息时指定Partition，就直接发送到Partition；按Key分配策略：若没有指定Partition，指定了Key，按照Key的hash值选择Partition；轮询策略：消息ProducerRecord未指定partition字段，key为null，轮询方式发送给各个分区；随机策略：每次都是随机将消息分配到每个分区，在较早版本中是默认的分区策略；自定义分区策略：实现org.apache.kafka.clients.producer.Partitioner接口，创建自定义分区器。',
  '| 分区策略 | 规则 |\n| --- | --- |\n| 指定分区（与写入策略无关） | Producer发送消息时指定Partition，直接发送到Partition |\n| 按Key分配策略 | 未指定Partition但指定Key时，按Key的hash值选择Partition |\n| 轮询策略 | ProducerRecord未指定partition字段、key为null时，轮询发送给各个分区 |\n| 随机策略 | 每次随机将消息分配到每个分区，在较早版本中是默认策略 |\n| 自定义分区策略 | 实现org.apache.kafka.clients.producer.Partitioner接口，创建自定义分区器 |',
  '未指定Partition且key为null采用轮询策略；指定Partition时直接发送到该分区；按Key分配按Key的hash值选择分区；随机策略是较早版本默认策略；自定义策略需实现Partitioner接口。'),

K('kb-u-016-030', 'Kafka消费模式',
  [72], 'comparison', 'keep', 'objective',
  '第72页“Kafka生产者和消费者”：消费模式说明（pull与push对比、pull的timeout机制）。',
  '消费模式：consumer采用pull（拉）模式从broker中读取数据。push（推）模式很难适应消费速率不同的消费者，因为消息发送速率是由broker决定的；它的目标是尽可能以最快速度传递消息，但是这样很容易造成consumer来不及处理消息，典型的表现就是拒绝服务以及网络拥塞；而pull模式则可以根据consumer的消费能力以适当的速率消费消息。pull模式不足之处：如果kafka没有数据，消费者可能会陷入循环中，一直返回空数据；针对这一点，Kafka的消费者在消费数据时会传入一个时长参数timeout，如果当前没有数据可消费，consumer会等待一段时间之后再返回，这段时长即为timeout。',
  '| 模式 | 特点 |\n| --- | --- |\n| pull（拉）模式 | Kafka consumer采用；consumer可根据自身消费能力以适当速率消费消息；不足是kafka无数据时可能陷入空循环，通过传入timeout在无数据时等待一段时间再返回 |\n| push（推）模式 | 消息发送速率由broker决定；很难适应消费速率不同的消费者，容易造成consumer来不及处理消息，表现为拒绝服务和网络拥塞 |',
  'Kafka消费者采用pull拉模式而非push推模式；push由broker决定发送速率容易压垮消费者；pull无数据时通过timeout等待避免空循环。'),

K('kb-u-016-031', 'Flink简介与核心特性',
  [75], 'concept_definition', 'keep', 'objective',
  '第75页“Flink简介”：框架定义、四大核心特性与典型应用场景表。',
  'Flink是一个分布式流处理框架，支持有状态计算和低延迟的大规模数据处理。核心特性：①真正的流处理：逐条处理数据（非微批次）；②低延迟高吞吐：毫秒级延迟，百万级事件/秒；③有状态计算：内置故障恢复（Checkpoint/Savepoint）；④多场景支持：批流一体（同一API处理静态/实时数据）。典型场景：实时推荐（淘宝“猜你喜欢”，用户行为实时分析）；金融风控（信用卡欺诈检测，复杂事件模式识别）；出行调度（滴滴动态定价，时空数据实时计算）。',
  '| 场景 | 典型案例 | 解决的问题 |\n| --- | --- | --- |\n| 实时推荐 | 淘宝“猜你喜欢” | 用户行为实时分析 |\n| 金融风控 | 信用卡欺诈检测 | 复杂事件模式识别 |\n| 出行调度 | 滴滴动态定价 | 时空数据实时计算 |\n\n| 核心特性 | 说明 |\n| --- | --- |\n| 真正的流处理 | 逐条处理数据（非微批次） |\n| 低延迟高吞吐 | 毫秒级延迟，百万级事件/秒 |\n| 有状态计算 | 内置故障恢复（Checkpoint/Savepoint） |\n| 多场景支持 | 批流一体（同一API处理静态/实时数据） |',
  'Flink是真正的流处理，逐条处理而非微批次；有状态计算内置Checkpoint/Savepoint故障恢复；支持批流一体；不要把Spark Streaming的微批次特点套到Flink上。'),

K('kb-u-016-032', 'Flink运行时架构四组件',
  [76, 77, 78], 'taxonomy_framework', 'keep', 'objective',
  '第76页“Flink架构”四组件总览；第77页JobManager与TaskManager职责；第78页ResourceManager与Dispatcher职责。',
  'Flink运行时架构主要包括四个不同的组件，它们会在运行流处理应用程序时协同工作：作业管理器（JobManager）、资源管理器（ResourceManager）、任务管理器（TaskManager）、分发器（Dispatcher）。JobManager（作业管理器）：控制一个应用程序执行的主进程，也就是说，每个应用程序都会被一个不同的JobManager所控制执行；JobManager会先接收到要执行的应用程序，这个应用程序会包括作业图（JobGraph）、逻辑数据流图（logical dataflow graph）和打包了所有的类、库和其它资源的JAR包；JobManager会向资源管理器（ResourceManager）请求执行任务必要的资源，也就是任务管理器（TaskManager）上的插槽（slot）；一旦它获取到了足够的资源，就会将执行图分发到真正运行它们的TaskManager上。TaskManager（任务管理器）：通常在Flink中会有多个TaskManager运行，每一个TaskManager都包含了一定数量的插槽（slots）；插槽的数量限制了TaskManager能够执行的任务数量；启动之后，TaskManager会向资源管理器注册它的插槽；收到资源管理器的指令后，TaskManager就会将一个或者多个插槽提供给JobManager调用；JobManager就可以向插槽分配任务（tasks）来执行了；在执行过程中，一个TaskManager可以跟其它运行同一应用程序的TaskManager交换数据。ResourceManager（资源管理器）：主要负责管理任务管理器（TaskManager）的插槽（slot），TaskManager插槽是Flink中定义的处理资源单元；Flink为不同的环境和资源管理工具提供了不同资源管理器，比如YARN、K8s以及standalone部署；当JobManager申请插槽资源时，ResourceManager会将有闲置插槽的TaskManager分配给JobManager；如果ResourceManager没有足够的插槽来满足JobManager的请求，它还可以向资源提供平台发起会话，以提供启动TaskManager进程的容器；另外，ResourceManager还负责终止空闲的TaskManager，释放计算资源。Dispatcher（分发器）：当一个应用被提交执行时，分发器就会启动并将应用移交给一个JobManager；由于是REST接口，所以Dispatcher可以作为集群的一个HTTP接入点，这样就能够不受防火墙阻挡；Dispatcher也会启动一个Web UI，用来方便地展示和监控作业执行的信息；Dispatcher在架构中可能并不是必需的，这取决于应用提交运行的方式。',
  '| 组件 | 职责 |\n| --- | --- |\n| JobManager（作业管理器） | 每个应用程序由一个JobManager控制执行；接收应用程序（JobGraph、逻辑数据流图、JAR包）；向ResourceManager请求TaskManager上的插槽（slot）；获取足够资源后将执行图分发到TaskManager |\n| TaskManager（任务管理器） | 多个TaskManager运行，每个包含一定数量插槽（slots），插槽数量限制可执行任务数量；启动后向ResourceManager注册插槽；收到指令后向JobManager提供插槽；JobManager向插槽分配任务；同一应用程序的TaskManager之间可交换数据 |\n| ResourceManager（资源管理器） | 管理TaskManager的插槽（处理资源单元）；为YARN、K8s、standalone等提供不同资源管理器；将闲置插槽的TaskManager分配给JobManager；插槽不足时向资源提供平台请求启动TaskManager容器；终止空闲TaskManager释放资源 |\n| Dispatcher（分发器） | 应用提交时启动并将应用移交给JobManager；REST接口可作为集群HTTP接入点，不易受防火墙阻挡；启动Web UI展示和监控作业执行信息；在架构中可能不是必需的，取决于应用提交运行的方式 |',
  'Flink运行时四组件为JobManager、ResourceManager、TaskManager、Dispatcher；TaskManager插槽数限制任务数；ResourceManager管理slot并可终止空闲TaskManager；Dispatcher是REST/HTTP接入点且可能不是必需的。'),

K('kb-u-016-033', 'Flink任务提交与组件交互流程',
  [79], 'mechanism_process', 'keep', 'objective',
  '第79页“Flink架构”：任务提交和组件交互流程图及九个步骤说明。',
  '任务提交和组件交互流程：1.APP提交应用给分发器，分发器提供了WEBUI和REST接口；2.将原始代码解析成作业，启动提交给JobManager；3.分析处理转换成执行图，知道了需要多少资源，JobManager向资源管理器请求slots；4.ResourceManager启动TaskManager；5.TaskManager启动后向ResourceManager注册slot；6.ResourceManager向TaskManager发出提供slot的指令；7.TaskManager向JobManager提供slot；8.JobManager在TaskManager提供的slot中提交要执行的任务；9.在执行任务过程中，TaskManager之间交互数据。',
  '| 步骤 | 交互内容 |\n| --- | --- |\n| 1 | APP提交应用给Dispatcher（Dispatcher提供WebUI和REST接口） |\n| 2 | 将原始代码解析成作业，启动提交给JobManager |\n| 3 | 分析处理转换成执行图，确定资源需求，JobManager向ResourceManager请求slots |\n| 4 | ResourceManager启动TaskManager |\n| 5 | TaskManager启动后向ResourceManager注册slot |\n| 6 | ResourceManager向TaskManager发出提供slot的指令 |\n| 7 | TaskManager向JobManager提供slot |\n| 8 | JobManager在TaskManager提供的slot中提交要执行的任务 |\n| 9 | 执行任务过程中，TaskManager之间交互数据 |',
  '流程顺序：Dispatcher→JobManager→ResourceManager请求slots→ResourceManager启动TaskManager→TaskManager注册slot→ResourceManager下发提供slot指令→TaskManager向JobManager提供slot→JobManager提交任务；执行过程中TaskManager之间交互数据。'),

K('kb-u-016-034', '响应式设计与移动端适配',
  [84], 'taxonomy_framework', 'keep', 'objective',
  '第84页“响应式设计与移动端适配方案”：响应式设计原理、移动端适配方案与移动端交互设计三张卡片。',
  '响应式设计原理：能够根据不同屏幕尺寸进行适配。移动端适配方案：viewport设置、rem/vw等相对单位使用、媒体查询等。移动端交互设计及体验优化技巧：触摸事件处理、页面滚动优化等。',
  '| 主题 | 要点 |\n| --- | --- |\n| 响应式设计原理 | 能够根据不同屏幕尺寸进行适配 |\n| 移动端适配方案 | viewport设置、rem/vw等相对单位使用、媒体查询等 |\n| 移动端交互设计及体验优化 | 触摸事件处理、页面滚动优化等 |',
  '响应式设计强调不同屏幕尺寸适配；移动端适配方案包括viewport设置、rem/vw相对单位、媒体查询；交互与体验优化包括触摸事件处理、页面滚动优化。'),

K('kb-u-016-035', '前端性能优化策略',
  [85], 'principle_policy', 'keep', 'objective',
  '第85页“性能优化策略及实践”：四个性能优化维度卡片。',
  '前端性能优化：熟练掌握前端性能优化技巧，如图片压缩、代码压缩、懒加载等；熟悉浏览器渲染原理及性能调优手段，如减少重绘重排、使用requestAnimationFrame等；了解Webpack等前端构建工具的配置及优化策略，提高打包速度和代码质量；具备实际项目性能优化经验，能够针对具体问题进行分析和解决。',
  '| 优化维度 | 手段 |\n| --- | --- |\n| 资源优化 | 图片压缩、代码压缩、懒加载等 |\n| 浏览器渲染性能 | 减少重绘重排、使用requestAnimationFrame等 |\n| 构建工具优化 | Webpack等前端构建工具的配置及优化策略，提高打包速度和代码质量 |\n| 实践经验 | 能够针对具体问题进行分析和解决 |',
  '图片压缩、代码压缩、懒加载属于前端性能优化技巧；减少重绘重排、requestAnimationFrame属于浏览器渲染性能调优；Webpack配置优化可提高打包速度和代码质量。'),

K('kb-u-016-036', '前后端数据交互与错误处理',
  [88, 89], 'comparison', 'keep', 'objective',
  '第88页“AJAX/Fetch/Axios等技术选型”三工具对比卡片；第89页“数据格式处理及错误处理机制”三块说明。',
  '技术选型对比：AJAX基于XMLHttpRequest对象进行异步通信，可实现局部刷新，但配置和调用方式相对繁琐；Fetch基于Promise设计的现代网络请求API，简洁易用，支持异步操作，但低版本浏览器兼容性较差；Axios基于Promise的HTTP库，可运行在浏览器端和Node.js中，提供丰富的配置选项和便捷的API，且支持取消请求、错误处理等高级功能。数据格式处理：熟悉JSON、XML等常见数据格式的解析和转换，确保前后端数据交互的正确性。错误处理机制：定义统一的错误码和错误信息，前端根据返回的错误码进行相应的处理，如提示用户、重新登录、跳转到错误页面等。异常捕获与处理：在前端代码中添加try-catch语句捕获异常，避免程序崩溃，同时记录异常信息并反馈给后端开发人员。',
  '| 工具 | 特点 |\n| --- | --- |\n| AJAX | 基于XMLHttpRequest对象进行异步通信，可实现局部刷新，配置和调用方式相对繁琐 |\n| Fetch | 基于Promise设计的现代网络请求API，简洁易用、支持异步操作，但低版本浏览器兼容性较差 |\n| Axios | 基于Promise的HTTP库，可运行在浏览器端和Node.js中，提供丰富配置选项和便捷API，支持取消请求、错误处理等高级功能 |\n\n| 处理主题 | 要点 |\n| --- | --- |\n| 数据格式处理 | 熟悉JSON、XML等常见数据格式的解析和转换，确保前后端数据交互正确性 |\n| 错误处理机制 | 定义统一错误码和错误信息，前端根据错误码提示用户、重新登录、跳转错误页面等 |\n| 异常捕获与处理 | 使用try-catch捕获异常，避免程序崩溃，记录异常信息并反馈后端开发人员 |',
  'AJAX基于XMLHttpRequest，Fetch和Axios基于Promise；Fetch低版本浏览器兼容性较差；Axios可同时运行在浏览器端和Node.js；异常捕获使用try-catch。'),

K('kb-u-016-037', '前端工程化与自动化工具',
  [92, 93, 94, 95], 'taxonomy_framework', 'keep', 'objective',
  '第92-95页：Webpack/Vite构建工具、ESLint/Prettier代码格式化工具、Jest/Cypress自动化测试框架、CI/CD流水线集成和部署经验。',
  '构建工具：熟练掌握Webpack的配置和优化技巧，如代码拆分、懒加载、缓存策略等，以提升打包效率和降低资源体积；深入了解Vite的特性和优势，如快速冷启动、模块热更新等，以及其在开发环境中的高效表现；对比Webpack和Vite在不同场景下的应用，根据项目需求选择合适的构建工具；积累实际项目中遇到的构建问题和解决方案。代码格式化工具：熟练掌握ESLint的规则配置和自定义规则编写，以统一团队代码风格和避免潜在问题；使用Prettier对代码进行自动格式化，确保代码风格的一致性，同时减少手动调整格式的繁琐工作；结合编辑器和IDE的集成功能，实现保存时自动格式化代码和检查潜在问题，提高开发效率；定期组织代码审查活动，利用ESLint和Prettier等工具检查代码质量，并分享使用经验和最佳实践。自动化测试框架：熟练掌握Jest测试框架的API和特性，编写单元测试和集成测试，确保代码质量和稳定性；结合测试覆盖率报告和持续集成工具，定期检查和优化测试用例，提高测试效率和准确性；使用Cypress进行端到端测试，模拟用户操作并验证页面功能和交互的正确性；分享自动化测试经验和最佳实践，推动团队提高测试意识和技能水平。CI/CD流水线：深入了解持续集成和持续部署的原理和流程，以及其在前端开发中的应用；熟练掌握主流CI/CD工具的配置和使用方法，如Jenkins、GitLab CI/CD等；结合项目需求和团队实际情况，设计和实现自动化构建、测试、部署的流水线；积累实际项目中遇到的CI/CD问题和解决方案，形成自己的流水线集成和部署经验总结。',
  '| 领域 | 工具/手段 | 要点 |\n| --- | --- | --- |\n| 构建工具 | Webpack | 配置和优化技巧：代码拆分、懒加载、缓存策略等，提升打包效率、降低资源体积 |\n| 构建工具 | Vite | 快速冷启动、模块热更新等特性，在开发环境中高效 |\n| 代码格式化 | ESLint | 规则配置和自定义规则编写，统一团队代码风格、避免潜在问题 |\n| 代码格式化 | Prettier | 自动格式化代码，确保代码风格一致性，减少手动调整格式工作 |\n| 自动化测试 | Jest | 编写单元测试和集成测试；结合覆盖率报告和持续集成工具检查优化测试用例 |\n| 自动化测试 | Cypress | 端到端测试，模拟用户操作并验证页面功能和交互正确性 |\n| CI/CD | Jenkins、GitLab CI/CD等 | 设计和实现自动化构建、测试、部署的流水线 |',
  'Webpack优化手段包括代码拆分、懒加载、缓存策略；Vite优势是快速冷启动、模块热更新；ESLint负责规则检查、Prettier负责自动格式化；Jest用于单元/集成测试，Cypress用于端到端测试；CI/CD主流工具包括Jenkins、GitLab CI/CD。'),

K('kb-u-016-038', '界面设计原则与动画性能',
  [97, 98], 'principle_policy', 'keep', 'objective',
  '第97页“用户界面设计原则和规范遵循”四项原则；第98页“动画效果实现及性能考量”四方面要点。',
  '用户界面设计原则：一致性：保持界面风格、布局、操作方式的一致性，降低用户学习成本；简洁明了：避免冗余信息和复杂操作，使用户能够快速理解界面功能和操作流程；灵活性：提供多种操作方式和自定义选项，满足不同用户的需求和习惯；稳定性：确保界面的稳定性和可靠性，减少出错概率和用户等待时间。动画效果实现及性能考量：动画效果选择：根据场景和需求选择合适的动画效果，如过渡动画、展示动画等；性能优化：通过减少动画帧数、降低元素复杂度、使用硬件加速等方式优化动画性能；兼容性处理：针对不同设备和浏览器进行兼容性处理，确保动画效果的正常显示和流畅度；防止过度使用：避免过多使用动画效果导致用户视觉疲劳和界面卡顿。',
  '| 界面设计原则 | 说明 |\n| --- | --- |\n| 一致性 | 保持界面风格、布局、操作方式的一致性，降低用户学习成本 |\n| 简洁明了 | 避免冗余信息和复杂操作，使用户快速理解界面功能和操作流程 |\n| 灵活性 | 提供多种操作方式和自定义选项，满足不同用户需求和习惯 |\n| 稳定性 | 确保界面稳定性和可靠性，减少出错概率和用户等待时间 |\n\n| 动画考量 | 要点 |\n| --- | --- |\n| 动画效果选择 | 根据场景和需求选择合适的动画效果（过渡动画、展示动画等） |\n| 性能优化 | 减少动画帧数、降低元素复杂度、使用硬件加速等方式 |\n| 兼容性处理 | 针对不同设备和浏览器进行兼容性处理，保证正常显示和流畅度 |\n| 防止过度使用 | 避免过多动画效果导致视觉疲劳和界面卡顿 |',
  '界面设计四原则为一致性、简洁明了、灵活性、稳定性；动画性能优化可通过减少动画帧数、降低元素复杂度、使用硬件加速等方式实现；应避免过度使用动画。'),

K('kb-u-016-039', '可访问性支持与国际化方案',
  [99, 100], 'principle_policy', 'keep', 'objective',
  '第99页“可访问性支持（无障碍设计）”四项要点；第100页“国际化支持方案”四方面内容。',
  '可访问性支持（无障碍设计）：语义化标签：使用语义化HTML标签，提高页面元素的可读性和可理解性；键盘导航：确保所有功能和操作都可以通过键盘完成，方便视障用户和肢体残障人士使用；辅助技术兼容：与屏幕阅读器等辅助技术兼容，提供无障碍的网页浏览体验；色彩和对比度：使用高对比度和易于区分的色彩方案，方便色盲和色弱用户识别界面元素。国际化支持方案：语言切换：提供多种语言切换选项，方便不同国家和地区的用户使用；本地化适配：针对不同地区和文化背景进行本地化适配，如日期格式、货币单位等；字符编码：使用Unicode字符编码，支持多种语言文字的显示和处理；国际化测试：进行国际化测试，确保在不同语言环境下的界面显示和功能正常。',
  '| 可访问性要点 | 说明 |\n| --- | --- |\n| 语义化标签 | 使用语义化HTML标签，提高页面元素的可读性和可理解性 |\n| 键盘导航 | 确保所有功能和操作都可以通过键盘完成，方便视障用户和肢体残障人士使用 |\n| 辅助技术兼容 | 与屏幕阅读器等辅助技术兼容，提供无障碍的网页浏览体验 |\n| 色彩和对比度 | 使用高对比度和易于区分的色彩方案，方便色盲和色弱用户识别界面元素 |\n\n| 国际化方面 | 说明 |\n| --- | --- |\n| 语言切换 | 提供多种语言切换选项，方便不同国家和地区用户使用 |\n| 本地化适配 | 针对不同地区和文化背景进行本地化适配，如日期格式、货币单位等 |\n| 字符编码 | 使用Unicode字符编码，支持多种语言文字的显示和处理 |\n| 国际化测试 | 确保在不同语言环境下的界面显示和功能正常 |',
  '可访问性四项为语义化标签、键盘导航、辅助技术兼容、色彩和对比度；国际化包括语言切换、本地化适配、字符编码（Unicode）、国际化测试。'),

K('kb-u-016-040', '浏览器兼容性与Polyfill',
  [102, 103, 104], 'comparison', 'keep', 'objective',
  '第102页“主流浏览器特性差异了解”；第103页“兼容性问题定位及解决方案”；第104页“Polyfill技术使用经验分享”。',
  '主流浏览器特性差异：渲染引擎：不同浏览器使用不同的渲染引擎，如WebKit、Blink、Gecko等，导致页面渲染效果存在差异；JavaScript引擎：各浏览器对JavaScript的支持程度和执行效率不同，需注意兼容性问题；CSS支持：不同浏览器对CSS的支持程度和实现方式有所不同，需关注各浏览器的兼容性表现。兼容性问题定位及解决方案：使用兼容性测试工具：如BrowserStack、CrossBrowserTesting等，模拟不同浏览器环境进行测试；分析用户反馈：收集用户反馈，定位具体浏览器及版本，复现并解决问题；制定兼容性策略：根据产品定位和用户需求，制定兼容性策略，如支持哪些浏览器及版本；兼容性修复方案：针对具体兼容性问题，采用相应的修复方案，如使用hack、降级处理等。Polyfill技术：Polyfill是一种用于实现浏览器兼容性的技术，通过为老版本浏览器提供缺失的API和功能，使其能够支持新技术；根据项目需求选择合适的Polyfill库，如core-js、babel-polyfill等；注意Polyfill的体积和性能影响，避免过度使用导致页面加载缓慢；针对特定需求，可以自定义Polyfill来实现特定功能的兼容性支持。',
  '| 浏览器差异维度 | 说明 |\n| --- | --- |\n| 渲染引擎 | 不同浏览器使用不同渲染引擎（WebKit、Blink、Gecko等），导致页面渲染效果存在差异 |\n| JavaScript引擎 | 各浏览器对JavaScript的支持程度和执行效率不同，需注意兼容性 |\n| CSS支持 | 不同浏览器对CSS的支持程度和实现方式有所不同 |\n\n| 兼容性/Polyfill要点 | 内容 |\n| --- | --- |\n| 兼容性测试工具 | BrowserStack、CrossBrowserTesting等模拟不同浏览器环境测试 |\n| 用户反馈分析 | 收集用户反馈，定位具体浏览器及版本，复现并解决 |\n| 兼容性策略 | 根据产品定位和用户需求制定支持哪些浏览器及版本的策略 |\n| 修复方案 | 针对具体问题采用hack、降级处理等 |\n| Polyfill概念 | 为老版本浏览器提供缺失的API和功能，使其支持新技术 |\n| Polyfill选择与注意 | core-js、babel-polyfill等；注意体积和性能影响，避免过度使用导致加载缓慢；可自定义Polyfill |',
  '浏览器差异来源于渲染引擎、JavaScript引擎和CSS支持；兼容性测试工具如BrowserStack、CrossBrowserTesting；Polyfill为老版本浏览器补齐API和功能，需注意体积和性能影响，常见库有core-js、babel-polyfill。'),

K('kb-u-016-041', '前端调试、版本控制与代码评审',
  [105, 107, 108], 'mechanism_process', 'keep', 'objective',
  '第105页“浏览器调试技巧”；第107页“Git版本控制使用经验”；第108页“代码评审流程参与和贡献”。',
  '浏览器调试技巧：熟练使用开发者工具：掌握Chrome、Firefox等主流浏览器的开发者工具使用技巧，如元素检查、网络抓包、性能分析等；调试JavaScript代码：利用开发者工具的调试功能，对JavaScript代码进行断点调试、变量监视等操作；CSS调试技巧：通过开发者工具的元素检查和样式调试功能，快速定位并修改CSS样式问题；响应式调试：使用开发者工具的响应式调试功能，模拟不同设备和屏幕尺寸进行页面测试和调整。Git版本控制：熟练掌握Git常用命令，如clone、branch、commit、merge等，能够高效地进行代码管理和版本控制；深入了解Git分支管理策略，能够根据项目需求合理创建、合并和删除分支；熟练使用Git协作流程，如pull request、code review等，能够与团队成员协作开发，提高代码质量。代码评审流程参与和贡献：积极参与代码评审流程，对他人代码提出建设性意见和建议，帮助团队成员提高代码质量；在代码评审中关注代码可读性、可维护性、性能等方面，确保项目代码质量符合标准；不断学习代码评审最佳实践，提高自身代码评审能力和水平。',
  '| 实践领域 | 要点 |\n| --- | --- |\n| 浏览器调试 | 使用Chrome、Firefox等开发者工具进行元素检查、网络抓包、性能分析；JavaScript断点调试、变量监视；CSS元素检查和样式调试；响应式调试模拟不同设备和屏幕尺寸 |\n| Git版本控制 | 常用命令clone、branch、commit、merge等；分支管理策略（创建、合并、删除分支）；协作流程pull request、code review等 |\n| 代码评审 | 对他人代码提出建设性意见和建议；关注可读性、可维护性、性能；持续学习代码评审最佳实践 |',
  '浏览器开发者工具支持元素检查、网络抓包、性能分析、JavaScript断点调试、CSS样式调试和响应式调试；Git常用命令包括clone、branch、commit、merge，协作流程包括pull request和code review；代码评审需关注可读性、可维护性、性能。'),

K('kb-u-016-042', '前端基础与协作能力要求',
  [82, 83, 87, 90], 'other', 'background', 'background',
  '第82-83页“HTML/CSS/JavaScript掌握程度”与前端框架能力卡片；第87页“接口文档阅读与理解能力”；第90页“前后端联调技巧和经验分享”。均为能力要求与经验总结，非客观理论结论。',
  '前端基础能力要求：熟练掌握HTML5新特性，如语义化标签、音视频处理、Canvas绘图等；深入理解JavaScript语言特性，包括ES6+新语法、异步编程、模块化等；精通CSS3动画、过渡、变形等视觉效果实现，熟悉CSS预处理器如Sass、Less；熟练掌握Vue、React等前端框架，了解其核心原理及适用场景；熟悉Angular、Ember等其他前端框架，能够根据不同需求选择合适的框架；了解前端框架与后端技术的结合方式，如前后端分离、RESTful API设计等。接口文档阅读与理解能力：仔细阅读接口文档（了解后端提供的接口地址、请求方法、参数、返回值等信息）；理解接口功能（明确每个接口的作用和使用场景，避免误用或滥用接口）；及时反馈问题（如发现接口文档有误或不明确的地方，应及时向后端开发人员反馈，以便及时修正）。前后端联调技巧：确定联调流程（明确前后端联调的步骤和顺序，如先测试单个接口再测试整个业务流程）；实时沟通与反馈（前后端开发人员应保持实时沟通，及时解决问题和调整接口设计）；使用模拟数据（在后端接口未开发完成时，前端可使用模拟数据进行开发和测试，提高开发效率）；总结与分享（联调结束后总结经验和教训，分享给团队成员）。',
  '| 能力项 | 主要内容 |\n| --- | --- |\n| HTML/CSS/JavaScript | HTML5新特性、JavaScript ES6+/异步/模块化、CSS3动画/过渡/变形、Sass/Less |\n| 前端框架 | Vue/React核心原理及适用场景；Angular/Ember等其他框架；前后端分离、RESTful API设计 |\n| 接口文档阅读 | 仔细阅读接口文档→理解接口功能→及时反馈问题 |\n| 前后端联调 | 确定联调流程、实时沟通与反馈、使用模拟数据、总结与分享 |',
  '本条为背景材料，不出题；HTML/CSS/JS掌握程度、前端框架、接口文档阅读与前后端联调均为能力要求与经验总结，未形成可客观判定的理论结论。'),

K('kb-u-016-043', '团队协作与持续学习要求',
  [109, 110], 'other', 'background', 'background',
  '第109页“跨部门沟通协作能力提升”；第110页“持续学习和分享精神培养”。均为软性能力与团队文化要求。',
  '跨部门沟通协作能力提升：了解其他部门的工作流程和需求，主动与其他部门成员建立联系，促进跨部门沟通协作；在跨部门协作中积极解决问题，提供技术支持和解决方案，推动项目顺利进行；不断提升自身沟通能力和协作精神，为团队创造更多价值。持续学习和分享精神培养：保持对前端技术的持续关注和热情，不断学习新技术和工具，提高自身技术水平；积极参加技术分享和交流活动，与团队成员分享自己的经验和见解，促进团队知识共享；鼓励团队成员进行技术探索和尝试，营造积极向上的团队氛围。',
  None,
  '本条为背景材料，不出题；属跨部门沟通协作与持续学习分享的软性要求。'),
]


def build_admission():
    rows = []
    for page, pcls, disp, reason, rej in PAGES:
        r = {
            'unit_id': UNIT,
            'page': page,
            'page_class': pcls,
            'disposition': disp,
            'reason': reason,
            'model': EXTOR,
            'gate_version': GATE,
        }
        if disp == 'reject':
            r['reject_reason'] = rej
        rows.append(r)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')


def render_kb(k):
    pages_str = '[' + ', '.join(str(p) for p in k['pages']) + ']'
    out = []
    out.append(f"## {k['kid']} {k['title']}\n")
    out.append(f"- unit_id: {UNIT}")
    out.append(f"- level: {LEVEL}")
    out.append(f"- course: {COURSE}")
    out.append(f"- source_pdf: {PDF}")
    out.append(f"- source_pages: {pages_str}")
    out.append(f"- disposition: {k['disp']}")
    out.append(f"- examability: {k['examability']}")
    out.append(f"- page_class: {k['pcls']}")
    out.append(f"- extractor: {EXTOR}")
    out.append(f"- prompt_version: {PV}")
    out.append(f"- gate_version: {GATE}")
    out.append(f"- evidence: {k['evidence']}")
    out.append("- verified: false\n")
    out.append(f"**要点**：{k['points']}\n")
    if k['chart']:
        out.append("**图表转述**：\n")
        out.append(k['chart'] + "\n")
    out.append(f"**易错点**：{k['traps']}\n")
    return '\n'.join(out)


def build_knowledge():
    out = []
    out.append('---')
    out.append(f'- unit_id: {UNIT}')
    out.append(f'- level: {LEVEL}')
    out.append(f'- course: {COURSE}')
    out.append(f'- source_pdf: {PDF}')
    out.append('- source_pages: [1, 111]')
    out.append(f'- extractor: {EXTOR}')
    out.append(f'- prompt_version: {PV}')
    out.append(f'- gate_version: {GATE}')
    out.append(f'- spec_version: {SPEC}')
    out.append('---\n')
    out.append(f'# {COURSE} · 知识点\n')
    for k in KBS:
        out.append(render_kb(k))
    with open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))


def Q(qid, qtype, kb, pages, stem, options, answer, explanation, difficulty, bloom):
    return {
        'id': qid,
        'type': qtype,
        'course_id': UNIT,
        'stem': stem,
        'options': options,
        'answer': answer,
        'explanation': explanation,
        'difficulty': difficulty,
        'bloom': bloom,
        'origin': 'generated',
        'source_kb_id': kb,
        'source_ref': {'pdf': PDF, 'pages': pages},
        'verified': False,
        'version': 1,
    }


QUESTIONS = [
Q('q-u-016-001', 'single', 'kb-u-016-001', [4],
  '关于TSF平台，下列描述正确的是（）。',
  ['A. 腾讯微服务平台的PaaS平台，围绕应用和微服务提供全生命周期管理、数据化运营、立体化监控和服务治理',
   'B. 一种关系型数据库管理系统，主要用于联机事务处理',
   'C. 仅用于前端页面构建和打包的工具链',
   'D. 一种基于IBM MQ的消息队列中间件'],
  'A',
  '第4页：腾讯微服务平台（Tencent Service Framework，TSF）是一个围绕着应用和微服务的PaaS平台，提供应用全生命周期管理、数据化运营、立体化监控和服务治理等功能。',
  1, 'remember'),

Q('q-u-016-002', 'judge', 'kb-u-016-002', [5],
  'TSF服务请求方启动时需要手动配置Consul注册中心的地址，才能完成服务注册与发现。',
  ['正确', '错误'],
  '错误',
  '第5页：支持服务自动注册和发现，服务请求方启动时自动注册到Consul，无须配置注册中心地址即可使用；服务运行过程中通过TSF SDK定时向TSF consul上报健康状态（心跳机制）。',
  2, 'understand'),

Q('q-u-016-003', 'single', 'kb-u-016-003', [6],
  'TSF分布式配置的优先级由高到低为（）。',
  ['A. 应用配置 > 全局配置 > JVM启动参数 > JAR包本地配置',
   'B. 全局配置 > 应用配置 > JVM启动参数 > JAR包本地配置',
   'C. JVM启动参数 > 应用配置 > 全局配置 > JAR包本地配置',
   'D. JAR包本地配置 > JVM启动参数 > 全局配置 > 应用配置'],
  'A',
  '第6页：配置优先级为应用配置 > 全局配置 > JVM启动参数 > JAR包本地配置；同名key以高优先级为准，多份远程配置根据发布时间合并。',
  1, 'remember'),

Q('q-u-016-004', 'single', 'kb-u-016-004', [7],
  '关于TSF服务限流规则，下列说法正确的是（）。',
  ['A. 可启用多条限流规则，满足任意一条限流规则即触发限流逻辑',
   'B. 只能启用一条限流规则，且必须满足全部条件才触发限流',
   'C. 限流规则在调用方（消费方）起作用，需在调用方配置',
   'D. 限流判断仅在控制台完成，业务请求不经过限流模块'],
  'A',
  '第7页：可启用多条限流规则，满足任意一条限流规则即触发限流逻辑；说明在T-CAM为服务方添加限流规则，限流规则在服务方起作用，请求发到服务方后由限流模块做限流判断。',
  2, 'understand'),

Q('q-u-016-005', 'single', 'kb-u-016-005', [8],
  'TSF服务熔断中，当下游服务属于比较重要的业务，只希望对异常实例进行熔断以避免全部实例被熔断导致服务雪崩时，应采用的隔离级别是（）。',
  ['A. 服务级别', 'B. 实例级别', 'C. API级别', 'D. 网关级别'],
  'B',
  '第8页：实例级别统计下游目标服务的单个实例的所有API，熔断对象为达到熔断触发条件的实例，适用于下游服务属于比较重要的业务，只对异常的实例进行熔断，避免所有实例被熔断后导致服务雪崩。',
  2, 'understand'),

Q('q-u-016-006', 'judge', 'kb-u-016-005', [9],
  '在TSF熔断机制的客户端熔断流程中，断路器处于Open状态时仍允许交易发到目的地server。',
  ['正确', '错误'],
  '错误',
  '第9页：根据当前断路器状态判断是否允许交易发到服务方，其中Closed允许交易发到目的地server，Open不允许交易发到目的地server，Half-Open放行部分交易到目的地server。',
  2, 'analyze'),

Q('q-u-016-007', 'single', 'kb-u-016-006', [12],
  'TSF中的微服务网关基于Spring Cloud中的（）实现。',
  ['A. Zuul', 'B. Eureka', 'C. Hystrix', 'D. Ribbon'],
  'A',
  '第12页：TSF中的微服务网关基于Spring Cloud中的Zuul实现，提供了符合微服务体系的灵活可自定义的网关功能。',
  1, 'remember'),

Q('q-u-016-008', 'single', 'kb-u-016-007', [14],
  '调用TSF微服务网关的API时，调用的URL格式为（）。',
  ['A. http://微服务网关服务名/网关访问context/服务编码/接口版本号/接口编码',
   'B. http://服务编码/微服务网关服务名/接口版本号/网关访问context/接口编码',
   'C. http://微服务网关服务名/接口编码/服务编码/网关访问context/接口版本号',
   'D. http://网关访问context/微服务网关服务名/服务编码/接口版本号/接口编码'],
  'A',
  '第14页：调用微服务网关的API时，调用的URL为http://微服务网关服务名/网关访问context/服务编码/接口版本号/接口编码。',
  2, 'remember'),

Q('q-u-016-009', 'single', 'kb-u-016-008', [18],
  '联机报文中，用于识别报文在传递过程中是否被篡改的组成部分是（）。',
  ['A. 报文头', 'B. 报文体', 'C. 报文鉴别信息', 'D. 报文附件信息'],
  'C',
  '第18页：报文鉴别信息用于识别报文在传递过程中是否被篡改，是无含义无序的字母、数字组合的字符串；报文头为报文处理、路由、跟踪及状态相关的技术信息，报文体为联机交易相关业务信息，报文附件信息为随报文携带的非结构化信息。',
  1, 'remember'),

Q('q-u-016-010', 'single', 'kb-u-016-009', [22],
  '用于记录交易在路径上各系统上的进出时间、执行状态等信息的日志类型是（）。',
  ['A. 监控日志', 'B. 运营日志', 'C. 流水日志', 'D. 安全审计日志'],
  'C',
  '第22页：流水日志实现端到端应用交易监控，记录交易在路径上各系统上的进出时间、执行状态等流水信息；监控日志记录异常信息，运营日志记录交易相关业务信息，安全审计日志用于安全事件分析。',
  1, 'remember'),

Q('q-u-016-011', 'judge', 'kb-u-016-010', [23],
  'TSF日志输出组件通过ServletFilter将标准报文中的技术字段填充到SLF4J的MDC中，并通过定义不同的Marker标记输出不同类型的日志信息。',
  ['正确', '错误'],
  '正确',
  '第23页：通过ServletFilter将标准报文中的技术字段以及其他日志规范需要的字段填充到开源日志框架SLF4J的MDC中，通过定义不同的Marker来标记输出不同类型的日志信息；并基于开源Log4j2的日志输出能力，借助配置pattern从MDC获取字段打印到日志内容中。',
  2, 'understand'),

Q('q-u-016-012', 'multi', 'kb-u-016-011', [28],
  '异步消息的特点包括（）。',
  ['A. 松耦合：生产者不需要感知消费者实例的情况，不需要通过服务发现机制获得消费者实例的网络地址',
   'B. 消息缓存：消息队列可以在消息被处理之前较长时间缓存消息',
   'C. 发布订阅模式：实现一条消息被多个消费者处理',
   'D. 流量削峰：流量高峰缓存消息，转为低流量长时间处理',
   'E. 强一致事务：要求生产者与消费者在同一事务中同步提交'],
  ['A', 'B', 'C', 'D'],
  '第28页列出异步消息四个特点：松耦合、消息缓存、发布订阅模式、流量削峰；页面未包含强一致事务要求。',
  2, 'understand'),

Q('q-u-016-013', 'single', 'kb-u-016-012', [29],
  '根据行内常用消息队列产品的使用场景，Kafka主要用于（）。',
  ['A. 现状系统使用',
   'B. 大数据领域、对日志进行收集处理',
   'C. 新产品新场景以及进行信创、企架改造的产品使用',
   'D. 替代所有关系型数据库'],
  'B',
  '第29页：我行内使用的消息队列产品主要有三种，IBM WebSphere MQ用于现状系统使用，Kafka用于大数据领域、对日志进行收集处理，TDMQ为目标产品、用于新产品新场景以及进行信创、企架改造的产品使用。',
  1, 'remember'),

Q('q-u-016-014', 'multi', 'kb-u-016-013', [32],
  'TDMQ支持的消费方式包括（）。',
  ['A. Exclusive（独占）', 'B. Failover', 'C. Share', 'D. Broadcast', 'E. RoundRobin'],
  ['A', 'B', 'C'],
  '第32页：TDMQ消费方式支持三种：Exclusive（独占）、Failover、Share。',
  1, 'remember'),

Q('q-u-016-015', 'judge', 'kb-u-016-013', [31],
  'TDMQ的多分区主题可以隔离单个Topic的生产消费性能，同时能够严格保证消息的顺序性。',
  ['正确', '错误'],
  '错误',
  '第31页：多分区可以隔离单个Topic的生产消费性能，但是无法保证顺序性。',
  2, 'understand'),

Q('q-u-016-016', 'multi', 'kb-u-016-014', [38],
  '消息中心T-MSC提供的服务包括（）。',
  ['A. 消息转换', 'B. 消息分发', 'C. 运维管理', 'D. 前端页面构建', 'E. 数据库备份恢复'],
  ['A', 'B', 'C'],
  '第38页：T-MSC包含消息转换（支持IBMMQ与TDMQ之间的应用消息通信）、消息分发（支持单元化rzone消息消费）、运维管理（对发送、消费、转换、分发失败的消息提供查询、补偿重发、监控告警等）。',
  2, 'remember'),

Q('q-u-016-017', 'judge', 'kb-u-016-015', [40],
  '若消息消费方为单元化部署，且部署在rzone，则需使用消息SDK方式消费消息。',
  ['正确', '错误'],
  '错误',
  '第40页：若消费方为单元化部署，且部署在rzone，则需使用消息分发方式；第38页也说明rzone消息消费在消息消费方为单元化部署且部署在rzone时，必须通过消息分发消费消息。',
  2, 'analyze'),

Q('q-u-016-018', 'single', 'kb-u-016-016', [42],
  '关于消息中心两版SDK的选择，下列说法正确的是（）。',
  ['A. 信创轻量版SDK在应用满足JDK1.8条件即可使用，仅提供基础的TDMQ消息收发功能',
   'B. 标准版SDK只需应用满足JDK1.8即可使用，不要求SpringBoot条件',
   'C. 信创轻量版SDK依赖鸿鹄平台架构，并遵循行内标准日志打印、标准报文头等规范',
   'D. 标准版SDK仅支持纯Java调用，无法在Spring架构中使用'],
  'A',
  '第42页：信创轻量版SDK应用满足JDK1.8条件即可使用，仅提供基础的TDMQ消息收发功能；标准版SDK需满足JDK1.8、springboot2.0条件方可使用，通常为上云组件使用，依赖鸿鹄平台架构，遵循行内标准日志打印、标准报文头等规范。',
  2, 'understand'),

Q('q-u-016-019', 'multi', 'kb-u-016-017', [45],
  '关于消息中心及TDMQ的使用要求，下列说法正确的是（）。',
  ['A. 原则上，应用必须通过消息中心SDK访问TDMQ集群，不可直接使用TDMQ原生SDK访问TDMQ',
   'B. 消息转换仅支持协议转换，报文内容透传，不会对报文内容和编码作任何改动',
   'C. 若IBMMQ报文大于4MB，需联系消息中心使用大报文专用IBMMQ集群',
   'D. 应用使用标准版SDK且消息落库时，需额外独立部署一个消息中心提供的客户端服务以进行数据清理及消息重发',
   'E. 消息分发适用于所有Rzone和非Rzone应用消费'],
  ['A', 'B', 'C', 'D'],
  '第45页：原则上应用必须通过消息中心SDK访问TDMQ集群，不可直接使用TDMQ原生SDK；消息转换仅支持协议转换、报文内容透传；IBMMQ报文大于4MB需使用大报文专用IBMMQ集群；消息落库并使用标准版SDK时需额外独立部署客户端服务；原则上非Rzone、Rzone应用消费应直接使用消息SDK消费，不应使用消息分发，故E错误。',
  2, 'understand'),

Q('q-u-016-020', 'multi', 'kb-u-016-018', [46],
  '应用在实现消息顺序消费时，需要关注的关键点包括（）。',
  ['A. 消息顺序发送：同一业务编号的消息需保证在一个线程内顺序发送，并关闭批量发送开关',
   'B. 消息顺序存储：当需保障同一主题内消息顺序时，申请TDMQ资源分区为1',
   'C. 消息顺序消费：消费者应当使用Exclusive或Failover实现消费有序',
   'D. 使用消息转换、消息分发服务保证顺序消息',
   'E. 多线程并发发送同一业务编号消息以提高吞吐'],
  ['A', 'B', 'C'],
  '第46页：顺序发送需针对同一业务编号的消息在一个线程内顺序发送并关闭批量发送开关；顺序存储需申请TDMQ资源分区为1；顺序消费应使用Exclusive或Failover；消息转换、消息分发服务内交易为多节点并发模式运行，不支持顺序消息，故D、E错误。',
  2, 'understand'),

Q('q-u-016-021', 'judge', 'kb-u-016-018', [47],
  '消息中心的消息保障不丢失但不保证不重复，建议最终消费方满足幂等性，以便在消息重复到达时能够正确处理。',
  ['正确', '错误'],
  '正确',
  '第47页：消息不丢，不保证不重，建议最终消费方满足幂等性，当消息重复到达时能够正确处理；页面还分别列出生产端和消费端导致消息重复的原因。',
  2, 'understand'),

Q('q-u-016-022', 'multi', 'kb-u-016-019', [50],
  'Hadoop的主要特点包括（）。',
  ['A. 高扩展性：集群可以方便灵活地扩展到数千个节点',
   'B. 成本低：允许通过部署普通廉价的机器组成集群处理大数据',
   'C. 效率高：通过并发数据，在节点之间动态并行地移动数据',
   'D. 高可靠性：自动维护数据多份复制，任务失败后能自动重新部署计算任务',
   'E. 强实时性：适用于毫秒级在线交易处理'],
  ['A', 'B', 'C', 'D'],
  '第50页：Hadoop特点包括高扩展性（scalability）、成本低（Economical）、效率高（Efficiency）、高可靠性（Reliability）；页面未将强实时性列为Hadoop特点。',
  2, 'understand'),

Q('q-u-016-023', 'multi', 'kb-u-016-020', [53],
  '关于MapReduce的特点与局限性，下列说法正确的有（）。',
  ['A. 易于编程：框架提供用于二次开发的接口，简单实现接口即可完成分布式程序',
   'B. 良好的扩展性：可处理数百TB甚至PB级别的离线数据',
   'C. 实时计算性能差：主要应用于离线作业，无法做到秒级或者亚秒级的数据响应',
   'D. 不能进行流式计算：主要针对静态数据集，数据不能动态变化',
   'E. 只适合GB级以下的小数据集处理'],
  ['A', 'B', 'C', 'D'],
  '第53页：MapReduce特点为易于编程、良好的扩展性、高容错性、适合海量数据的离线处理（可处理GB、TB和PB级别的数据量）；局限性为实时计算性能差、不能进行流式计算。E错误。',
  2, 'understand'),

Q('q-u-016-024', 'single', 'kb-u-016-021', [54],
  'YARN中，一台机器上一个、负责管理本机计算资源，并根据ResourceManager命令启动Container、监视容器资源使用情况、向ResourceManager汇报资源使用情况的是（）。',
  ['A. ResourceManager', 'B. NodeManager', 'C. ApplicationMaster', 'D. Driver'],
  'B',
  '第54页：NodeManager（NM）是YARN中的从角色，一台机器上一个，负责管理本机上的计算资源；根据RM命令启动Container容器、监视容器的资源使用情况，并向RM主角色汇报资源使用情况。',
  1, 'remember'),

Q('q-u-016-025', 'single', 'kb-u-016-022', [57],
  '关于Hive的定位与特点，下列说法正确的是（）。',
  ['A. Hive是关系型数据库，主要用于联机事务处理',
   'B. Hive是构建于Hadoop集群之上的数据仓库应用，本质是将HSQL转化成MapReduce程序',
   'C. Hive支持实时查询和行级更新',
   'D. Hive不支持SQL查询，只能通过命令行逐条操作'],
  'B',
  '第56、57页：Hive是Facebook开发、构建于Hadoop集群之上的数据仓库应用，2008年贡献给Apache；Hive是基于Hadoop的数据仓库工具，能将SQL查询转变成MapReduce/Spark任务执行，本质是将HSQL转化成MapReduce程序；Hive不是关系型数据库、不用于联机事务处理、不支持实时查询和行级更新。',
  2, 'understand'),

Q('q-u-016-026', 'single', 'kb-u-016-023', [58],
  'Hive架构中，负责将HQL语句转化为抽象语法树、再将抽象语法树编译成MapReduce任务的核心组件是（）。',
  ['A. Meta Store', 'B. Driver', 'C. Thrift Server', 'D. CLI'],
  'B',
  '第58页：Driver是Hive执行的核心流程，解释器将HQL语句转化为抽象的语法树（提取关键字），编译器将抽象语法树编译成mapreduce任务，优化器对编译结果进行优化（任务的合并），最后由Executor执行。',
  2, 'remember'),

Q('q-u-016-027', 'single', 'kb-u-016-023', [59],
  'Hive元数据表中，用于存储Hive表字段信息（字段注释、字段名、字段类型、字段序号）的是（）。',
  ['A. DBS', 'B. TBLS', 'C. COLUMNS_V2', 'D. PARTITIONS'],
  'C',
  '第59页：COLUMNS_V2存储Hive表字段信息（字段注释、字段名、字段类型、字段序号），关联键CD_ID；DBS存储元数据库信息、存放HDFS路径信息；TBLS存储所有hive表的基本信息；PARTITIONS存储Hive表分区信息。',
  2, 'remember'),

Q('q-u-016-028', 'single', 'kb-u-016-024', [61],
  'Spark框架中，以弹性分布式数据集（RDD）为数据抽象、提供Java/Scala/Python/R语言的API的核心模块是（）。',
  ['A. Spark SQL', 'B. Spark Streaming', 'C. Spark Core', 'D. Spark MLlib'],
  'C',
  '第61页：Spark Core是Spark的核心，核心功能均由Spark Core模块提供，是Spark运行的基础；Spark Core以弹性分布式数据集（RDD）为数据抽象，提供Java、Scala、Python、R语言的API，可以编程进行海量离线数据批处理计算。',
  1, 'remember'),

Q('q-u-016-029', 'single', 'kb-u-016-025', [62],
  'Spark中，负责执行任务中的main方法、将用户程序转化为作业（job）并在Executor之间调度任务的角色是（）。',
  ['A. Driver', 'B. Executor', 'C. NodeManager', 'D. ApplicationMaster'],
  'A',
  '第62页：Spark框架的两个核心角色是Driver和Executor；Driver是Spark驱动器节点，用于执行Spark任务中的main方法，负责实际代码的执行工作，主要负责将用户程序转化为作业（job）、在Executor之间调度任务（task）、跟踪Executor的执行情况、通过UI展示查询运行情况。',
  1, 'remember'),

Q('q-u-016-030', 'single', 'kb-u-016-026', [64],
  'Spark on YARN的Client模式与Cluster模式的差别是（）。',
  ['A. Driver运行的位置', 'B. Executor的数量', 'C. 是否使用HDFS存储', 'D. 是否使用RDD数据抽象'],
  'A',
  '第64页：Spark On YARN有两种运行模式，一种是Cluster模式，一种是Client模式；两种模式的差别是Driver运行的位置。Client模式的Driver运行在客户端进程中，一般用于测试；Cluster模式的Driver运行在YARN容器内部，与ApplicationMaster在同一个容器内，一般应用于实际生产环境。',
  1, 'remember'),

Q('q-u-016-031', 'multi', 'kb-u-016-027', [68],
  'Kafka的主要生态角色包括（）。',
  ['A. Producers：应用程序将消息数据放入到Kafka集群中',
   'B. Connectors：Kafka的连接器将数据库中的数据导入到Kafka，同时将Kafka的数据导出到数据库中',
   'C. Stream Processors：流处理器从Kafka中拉取数据，同时将数据写入到Kafka中',
   'D. Consumers：应用程序将消息数据从Kafka集群中拉取出来',
   'E. Transaction Coordinator：负责关系型数据库事务提交'],
  ['A', 'B', 'C', 'D'],
  '第68页：Kafka主要生态角色包括Producers、Connectors、Stream Processors、Consumers；页面未将关系型数据库事务协调器列为Kafka生态角色。',
  2, 'remember'),

Q('q-u-016-032', 'multi', 'kb-u-016-028', [69],
  '关于Kafka中消费者组（Consumer Group）和分区的描述，正确的有（）。',
  ['A. 消费者组由多个consumer组成',
   'B. 消费者组内每个消费者负责消费不同分区的数据',
   'C. 一个分区只能被同组的一个消费者消费',
   'D. 消费者组之间互不影响',
   'E. 一个分区可以同时属于多个主题'],
  ['A', 'B', 'C', 'D'],
  '第69页：Consumer Group（CG）由多个consumer组成，消费者组内每个消费者负责消费不同分区的数据，一个分区只能被同组的一个消费者消费，消费者组之间互不影响；Partition定义明确一个分区只属于一个主题，故E错误。',
  2, 'understand'),

Q('q-u-016-033', 'single', 'kb-u-016-029', [70],
  'Kafka生产者发送消息时未指定Partition字段且key为null，采用的分区策略是（）。',
  ['A. 指定分区策略', 'B. 按Key分配策略', 'C. 轮询策略', 'D. 随机策略'],
  'C',
  '第70页：轮询策略指消息ProducerRecord未指定partition字段、key为null时，轮询方式发送给各个分区；若Producer在发送消息时指定Partition则直接发送到Partition；指定Key时按照Key的hash值选择Partition。',
  2, 'understand'),

Q('q-u-016-034', 'single', 'kb-u-016-030', [72],
  'Kafka消费者采用的消费模式是（）。',
  ['A. push（推）模式', 'B. pull（拉）模式', 'C. 广播模式', 'D. 轮询推送模式'],
  'B',
  '第72页：consumer采用pull（拉）模式从broker中读取数据；push模式很难适应消费速率不同的消费者，消息发送速率由broker决定，容易造成consumer来不及处理消息；pull模式无数据时可通过timeout等待一段时间再返回。',
  1, 'remember'),

Q('q-u-016-035', 'single', 'kb-u-016-031', [75],
  'Flink核心特性中，关于“真正的流处理”的描述正确的是（）。',
  ['A. 按微批次处理数据', 'B. 逐条处理数据（非微批次）', 'C. 仅支持离线批处理', 'D. 不支持状态计算'],
  'B',
  '第75页：Flink是分布式流处理框架，支持有状态计算和低延迟的大规模数据处理；核心特性包括真正的流处理（逐条处理数据，非微批次）、低延迟高吞吐（毫秒级延迟、百万级事件/秒）、有状态计算（内置故障恢复Checkpoint/Savepoint）、多场景支持（批流一体）。',
  1, 'remember'),

Q('q-u-016-036', 'judge', 'kb-u-016-032', [78],
  'Dispatcher（分发器）在Flink架构中是必需的，不能根据应用提交运行的方式省略。',
  ['正确', '错误'],
  '错误',
  '第78页：Dispatcher在架构中可能并不是必需的，这取决于应用提交运行的方式；Dispatcher作为集群HTTP接入点（REST接口），并启动Web UI用于展示和监控作业执行信息。',
  2, 'analyze'),

Q('q-u-016-037', 'single', 'kb-u-016-033', [79],
  '根据Flink任务提交和组件交互流程，TaskManager启动后首先（）。',
  ['A. 向ResourceManager注册slot',
   'B. 向JobManager提供slot',
   'C. 直接执行任务并向Dispatcher返回结果',
   'D. 将应用提交给JobManager'],
  'A',
  '第79页流程：APP提交应用给分发器；分发器将原始代码解析成作业，启动提交给JobManager；JobManager向ResourceManager请求slots；ResourceManager启动TaskManager；TaskManager启动后向ResourceManager注册slot；ResourceManager向TaskManager发出提供slot的指令；TaskManager向JobManager提供slot；JobManager在slot中提交要执行的任务；执行过程中TaskManager之间交互数据。',
  2, 'understand'),

Q('q-u-016-038', 'single', 'kb-u-016-034', [84],
  '关于响应式设计与移动端适配，下列说法正确的是（）。',
  ['A. 响应式设计需要根据不同屏幕尺寸进行适配',
   'B. 移动端适配只能使用固定像素，不能使用viewport设置',
   'C. rem/vw等相对单位和媒体查询不属于移动端适配方案',
   'D. 移动端交互设计不需要考虑触摸事件处理'],
  'A',
  '第84页：响应式设计原理是能够根据不同屏幕尺寸进行适配；移动端适配方案包括viewport设置、rem/vw等相对单位使用、媒体查询等；移动端交互设计及体验优化包括触摸事件处理、页面滚动优化等。',
  1, 'remember'),

Q('q-u-016-039', 'single', 'kb-u-016-035', [85],
  '关于前端性能优化策略，下列说法正确的是（）。',
  ['A. 前端性能优化可采用图片压缩、代码压缩、懒加载等手段',
   'B. 减少重绘重排、使用requestAnimationFrame不属于浏览器渲染性能优化手段',
   'C. Webpack等前端构建工具的配置优化与打包速度、代码质量无关',
   'D. 图片压缩会降低性能，应避免使用'],
  'A',
  '第85页：熟练掌握前端性能优化技巧，如图片压缩、代码压缩、懒加载等；熟悉浏览器渲染原理及性能调优手段，如减少重绘重排、使用requestAnimationFrame等；了解Webpack等前端构建工具的配置及优化策略，提高打包速度和代码质量。',
  2, 'understand'),

Q('q-u-016-040', 'single', 'kb-u-016-036', [88],
  '关于AJAX/Fetch/Axios技术选型，下列说法正确的是（）。',
  ['A. AJAX基于Promise设计，是现代网络请求API，旧浏览器兼容性较差',
   'B. Fetch基于XMLHttpRequest对象进行异步通信，配置和调用方式相对繁琐',
   'C. Axios基于Promise的HTTP库，可运行在浏览器端和Node.js中，提供丰富配置选项和便捷API，支持取消请求、错误处理等',
   'D. Axios只能在浏览器端运行，不能用于Node.js'],
  'C',
  '第88页：AJAX基于XMLHttpRequest对象进行异步通信，可实现局部刷新，但配置和调用方式相对繁琐；Fetch基于Promise设计的现代网络请求API，简洁易用、支持异步操作，但低版本浏览器兼容性较差；Axios基于Promise的HTTP库，可运行在浏览器端和Node.js中，提供丰富配置选项和便捷API，并支持取消请求、错误处理等高级功能。',
  2, 'understand'),

Q('q-u-016-041', 'single', 'kb-u-016-037', [92, 93, 94, 95],
  '关于前端工程化与自动化工具，下列说法正确的是（）。',
  ['A. Vite具有快速冷启动、模块热更新等特点，Webpack可通过代码拆分、懒加载、缓存策略等配置优化打包',
   'B. ESLint只能格式化代码，不能配置规则或检查代码问题',
   'C. Jest用于端到端测试，Cypress只能编写单元测试',
   'D. CI/CD流水线只需要人工部署，不需要自动化构建与测试'],
  'A',
  '第92-95页：Webpack可通过代码拆分、懒加载、缓存策略等优化打包效率和降低资源体积；Vite具有快速冷启动、模块热更新等特点；ESLint用于规则配置和代码检查，Prettier用于自动格式化；Jest用于编写单元测试和集成测试，Cypress用于端到端测试；CI/CD结合Jenkins、GitLab CI/CD等工具实现自动化构建、测试、部署。',
  2, 'understand'),

Q('q-u-016-042', 'single', 'kb-u-016-038', [97],
  '根据页面设计原则，为了“避免冗余信息和复杂操作，使用户能够快速理解界面功能和操作流程”，应遵循的原则是（）。',
  ['A. 一致性', 'B. 简洁明了', 'C. 灵活性', 'D. 稳定性'],
  'B',
  '第97页：用户界面设计四项原则为一致性（保持界面风格、布局、操作方式的一致性，降低用户学习成本）、简洁明了（避免冗余信息和复杂操作，使用户能够快速理解界面功能和操作流程）、灵活性（提供多种操作方式和自定义选项，满足不同用户的需求和习惯）、稳定性（确保界面稳定性和可靠性，减少出错概率和用户等待时间）。',
  1, 'remember'),

Q('q-u-016-043', 'single', 'kb-u-016-039', [99],
  '下列不属于可访问性支持（无障碍设计）要求的是（）。',
  ['A. 使用语义化HTML标签，提高页面元素的可读性和可理解性',
   'B. 确保所有功能和操作都可以通过键盘完成',
   'C. 使用高对比度和易于区分的色彩方案',
   'D. 强制用户只能使用鼠标完成所有操作'],
  'D',
  '第99页：可访问性支持包括语义化标签、键盘导航、辅助技术兼容（与屏幕阅读器等辅助技术兼容）、色彩和对比度（使用高对比度和易于区分的色彩方案）；页面未要求强制使用鼠标，且键盘导航要求所有功能和操作可通过键盘完成。',
  1, 'understand'),

Q('q-u-016-044', 'single', 'kb-u-016-040', [104],
  'Polyfill技术的作用是（）。',
  ['A. 为老版本浏览器提供缺失的API和功能，使其能够支持新技术',
   'B. 将后端数据库转换为前端页面',
   'C. 对所有网络传输数据进行加密',
   'D. 替代浏览器的渲染引擎'],
  'A',
  '第104页：Polyfill是一种用于实现浏览器兼容性的技术，通过为老版本浏览器提供缺失的API和功能，使其能够支持新技术；可选择core-js、babel-polyfill等Polyfill库，并注意体积和性能影响。',
  1, 'remember'),

Q('q-u-016-045', 'single', 'kb-u-016-041', [105, 107, 108],
  '根据浏览器调试与前端协作实践，下列说法正确的是（）。',
  ['A. 浏览器开发者工具可用于元素检查、网络抓包、性能分析，以及JavaScript断点调试和CSS样式检查',
   'B. Git只能用于单人本地备份，不能支持分支管理和团队协作',
   'C. 代码评审只需检查代码能否编译，不需要关注可读性、可维护性和性能',
   'D. 响应式调试不需要模拟不同设备和屏幕尺寸'],
  'A',
  '第105页：熟练使用Chrome、Firefox等主流浏览器开发者工具，如元素检查、网络抓包、性能分析等；利用开发者工具调试功能对JavaScript代码断点调试、变量监视；通过元素检查修改CSS样式；使用响应式调试模拟不同设备和屏幕尺寸。第107页Git支持clone、branch、commit、merge等常用命令及pull request、code review等协作流程；第108页代码评审需关注代码可读性、可维护性、性能等方面。',
  2, 'understand'),
]


def build_questions():
    with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for q in QUESTIONS:
            f.write(json.dumps(q, ensure_ascii=False) + '\n')


def build_notes():
    disp_count = {'keep': 0, 'background': 0, 'reject': 0, 'review': 0}
    for _, _, d, _, _ in PAGES:
        disp_count[d] += 1
    q_types = {'single': 0, 'multi': 0, 'judge': 0}
    for q in QUESTIONS:
        q_types[q['type']] += 1
    lines = [
        f'# {UNIT} 初级/22-新增-技术平台应用（初级）（111 页）判定笔记',
        '',
        '来源：`work/u-016/pages/pNNN.jpg` 逐页视觉复核（28 张 2×2 网格 + 关键页单页复核）；'
        '第65页为第64页重复页，已按 `DUPLICATE_LAYOUT` 记录。',
        '',
        '| 页 | page_class | 处置 | 说明 |',
        '| --- | --- | --- | --- |',
    ]
    for page, pcls, disp, reason, rej in PAGES:
        suffix = f'（{rej}）' if rej else ''
        lines.append(f'| {page} | {pcls} | {disp} | {reason}{suffix} |')
    lines += [
        '',
        f"页判定汇总：keep {disp_count['keep']}、background {disp_count['background']}、"
        f"reject {disp_count['reject']}、review {disp_count['review']}，共 {len(PAGES)} 页。",
        '',
        f"知识点 {len(KBS)} 条：objective {sum(1 for k in KBS if k['examability'] == 'objective')} 条，"
        f"background {sum(1 for k in KBS if k['examability'] == 'background')} 条。",
        f"题目 {len(QUESTIONS)} 道：single {q_types['single']}、multi {q_types['multi']}、"
        f"judge {q_types['judge']}；全部关联 keep+objective 知识点，每个知识点最多 2 题，总题数 ≤ 50。",
        '',
    ]
    with open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))


if __name__ == '__main__':
    build_admission()
    build_knowledge()
    build_questions()
    build_notes()
    print('u-016 outputs built:',
          f"pages={len(PAGES)}, kbs={len(KBS)}, questions={len(QUESTIONS)}")
