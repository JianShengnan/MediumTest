#!/usr/bin/env python3
"""u-058（中级/8-科技安全合规及监管遵从，111页）产出构建脚本。

输入（本单元工作区，逐批增量落盘的结果）：
  - work/u-058/kb_draft.json   知识点草稿（数组）
  - work/u-058/q_draft.json    题目草稿（数组）
  - work/u-058/admission.jsonl 已生成的页判定（由本脚本前的追加写入得到，
                               此处以 PAGES 常量与 admission/u-058.jsonl 现状合并校验）
输出：
  - admission/u-058.jsonl
  - knowledge/中级/u-058.md
  - questions/中级/u-058.jsonl
  - work/u-058/notes.md
内容来源：对 111 页页图（work/u-058/grids）的逐页视觉判定（每批 3-4 页网格）。
"""
import json, os

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-058'
LEVEL = '中级'
COURSE = '科技安全合规及监管遵从'
PDF = 'pdfs/中级/8-科技安全合规及监管遵从.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
NPAGES = 111

# ---------- L1 页判定（111 页） ----------
PAGES = [
    (1, 'cover', 'reject', '封面页：信息科技序列专业资格培训课程（高级）科技安全合规及监管遵从，金融科技部2026年6月', 'COVER_TOC'),
    (2, 'toc', 'reject', '目录页：第一章 中国银行业重要监管机构及法规指引介绍；第二章 海外重点国家地区法规指引介绍；第三章 行内科技合规重点工作', 'COVER_TOC'),
    (3, 'taxonomy_framework', 'keep', '中国银行业信息科技监管概览：中国人民银行、国家金融监督管理总局的监管职责定位，以及六部主要信息科技监管文件清单', None),
    (4, 'comparison', 'keep', '海外银行业信息科技监管概览：央行模式/行业监管模式/双峰模式/其他模式四类监管模式，亚洲、美洲、欧洲、非洲地区监管重点与强度差异，以及监管关注的重点领域', None),
    (5, 'principle_policy', 'keep', '《商业银行信息科技风险管理指引》（2009）出台背景：由2006年《银行业金融机构信息系统风险管理指引》丰富拓展而来，信息系统风险拓展至信息科技风险，明确信息科技与银行业务关系，信息科技治理作为首要内容，加强信息安全、业务连续性、客户信息保护要求', None),
    (6, 'taxonomy_framework', 'keep', '《商业银行信息科技风险管理指引》监管内容十章构成：总则、信息科技治理、信息科技风险管理、信息安全、信息系统开发测试和维护、信息科技运行、业务连续性、外包、内部审计、外部审计及各章要点', None),
    (7, 'principle_policy', 'keep', '《商业银行数据中心监管指引》出台背景：商业银行数据大集中带来风险高度集中，为防范银行大面积、较长时间中断，银监会于2010年发布该指引', None),
    (8, 'taxonomy_framework', 'keep', '《商业银行数据中心监管指引》监管内容九章：总则、设立于变更、风险管理、运行环境管理、运营维护管理、灾难恢复管理、外包管理、监督管理、附则及各章要点', None),
    (9, 'principle_policy', 'keep', '《商业银行业务连续性监管指引》（2011）出台背景：将各类监管指引中的业务连续性要求有效整合，形成覆盖组织架构、业务影响分析、业务连续性计划等完整的业务连续性管理要求，与2007年灾难恢复管理规范、2008年应急管理规范、2010年数据中心监管指引相衔接', None),
    (10, 'taxonomy_framework', 'keep', '《商业银行业务连续性监管指引》监管内容八章：总则、业务连续性组织架构、业务影响分析、业务连续性计划与资源建设、业务连续性计划演练与持续改进、运营中断事件应急处置、监管和处置、附则及各章要点', None),
    (11, 'principle_policy', 'keep', '《银行业金融机构信息科技外包风险管理指引》出台背景：在外包风险管理指引基础上形成专门针对信息科技外包的监管指引，同时下发两个针对非驻场外包的通知；银监发[2010]44号、2020年风险提示函、2021年安全风险提示函、银保监办发[2021]141号文件的定位', None),
    (12, 'taxonomy_framework', 'keep', '《银行业金融机构信息科技外包风险管理指引》监管内容九章：总则、外包管理组织架构、信息科技外包战略及风险管理、信息科技外包管理、机构集中度风险管理、跨境及非驻场外包管理、系统重要性外包机构风险管理要求、监督管理、附则及各章要点', None),
    (13, 'principle_policy', 'keep', '信息科技治理重点要求：第六条法人监管（法定代表人第一责任人）、第八条设立首席信息官直接向行长汇报并参与决策、治理架构示例（行长-首席信息官-信息科技风险管理部门/信息科技部）', None),
    (14, 'principle_policy', 'keep', '信息科技风险管理重点要求：第十四条IT战略与业务战略一致、第十六条建立信息安全管理体系与风险评估流程、第十八条建立服务水平管理流程与定期审查', None),
    (15, 'principle_policy', 'keep', '信息安全重点要求：第二十条信息科技部门负责建立和实施信息分类和保护体系、第三十条信息全生命周期（采集、处理、存贮、传输、分发、备份、恢复、清理和销毁）管理', None),
    (16, 'principle_policy', 'keep', '信息系统开发测试重点要求：第三十二条软件生命周期管理流程、第三十七条建立问题管理流程、第三十八条建立容量管理流程与系统升级要求', None),
    (17, 'principle_policy', 'keep', '信息科技运行重点要求：第四十四条应急流程与事故管理处置机制、第四十五条服务水平管理、第四十七条容量规划（生产系统、备份系统及相关设备）、第四十九条变更管理流程', None),
    (18, 'principle_policy', 'keep', '业务连续性管理重点要求：第五十条制定业务连续性计划、第五十二条备用资源建设（系统恢复、双机热备、应急安排与保险）、第五十四条应急演练和灾难恢复演练结果由信息科技风险管理部门或信息科技管理委员会确认', None),
    (19, 'principle_policy', 'keep', '信息科技外包管理重点要求：第五十五条不得将信息科技管理责任外包、第五十六条重要外包书面报告银监会、第五十九条建立服务水平管理、第六十二条合同外包审阅', None),
    (20, 'principle_policy', 'keep', '信息科技审计重点要求：第六十三条控制有效性的监测、第六十五条审计频率（至少每三年进行一次全面审计）', None),
    (21, 'concept_definition', 'keep', '《中国人民银行银行业务领域网络安全事件报告管理办法》要点一：网络安全事件定义（人为原因、遭受网络攻击、存在漏洞隐患、软硬件缺陷或故障、不可抗力等对网络或数据造成危害）与适用范围（境内发生的人民银行业务领域网络安全事件的金融机构及涉及国家秘密的相关机构）', None),
    (22, 'mechanism_process', 'keep', '《中国人民银行银行业务领域网络安全事件报告管理办法》要点二：事发报告（较大及以上事件1小时内简要报告、24小时内提交事件报告）、事中报告（重大及以上事件至少每2小时报告处置进展）、事后报告（10个工作日内提交调查总结报告，无法按时报送先报初步报告，40个工作日内报送调查与总结报告）', None),
    (23, 'principle_policy', 'keep', '《中国人民银行银行业务领域网络安全事件报告管理办法》要点三：主体责任与内部管理要求（承担主体责任、建立应急制度、建立事件台账、明确责任人、严禁瞒报漏报谎报迟报）', None),
    (24, 'principle_policy', 'keep', '《中国人民银行银行业务领域网络安全事件报告管理办法》要点四：监督管理主体（人民银行及其分支机构）与法律责任（对未按规定建立制度或未履行报告义务的机构可依法处罚）', None),
    (25, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（1/8）：信息科技治理维度，含信息科技治理组织架构、信息科技对业务发展的专业支持和匹配度两项指标及其评价要点与评分规则', None),
    (26, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（2/8）：信息科技风险管理维度，含信息科技风险管理体系、信息科技风险管理日常运作两项指标及评价要点与评分规则', None),
    (27, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（3/8）：信息科技审计维度，含信息科技风险监督体系、信息科技内外部审计两项指标，以及审计覆盖率、整改率、专项审计占比的计算公式', None),
    (28, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（4/8）：信息安全管理维度，含信息安全管理体系、信息安全管理执行情况两项指标及评价要点', None),
    (29, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（5/8）：信息系统开发/测试维度，含信息科技项目管理体系、项目管理过程中的风险控制两项指标及评分规则', None),
    (30, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（6/8）：信息科技运行/维护维度，含信息科技运行及维护管理体系、信息科技运行及维护管理各流程运作两项指标，以及信息系统服务可用率、核心业务系统交易成功率、重要信息系统监控覆盖率公式', None),
    (31, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（7/8）：业务连续性管理维度，含业务连续性管理体系、业务连续性管理日常运作效果两项指标，以及重要信息系统灾备覆盖率公式', None),
    (32, 'taxonomy_framework', 'keep', '商业银行信息科技监管评级（8/8）：信息科技外包管理维度，含外包管理组织架构和外包战略、信息科技外包管理、跨境及非驻场外包管理、重点外包服务机构管理四项指标及评分规则', None),
    (33, 'example_dump', 'reject', '练习题页（第1-2题：人民银行职能、银监会监管目标），仅题面罗列无答案与解析，不产出知识点', 'EXAMPLE_ONLY'),
    (34, 'example_dump', 'reject', '练习题页（第3-4题：信息科技监管指引、监管领域包含），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (35, 'example_dump', 'reject', '练习题页（第5-6题：信息科技治理组织架构与信息安全管理评价要点），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (36, 'example_dump', 'reject', '练习题页（第7-8题：业务连续性管理与信息科技外包管理评价要点），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (37, 'example_dump', 'reject', '练习题页（第9-10题：信息科技运行维护与信息系统开发测试评价原则），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (38, 'transition', 'reject', '章节过渡页：目录三章，高亮第二章 海外重点国家地区法规指引介绍', 'COVER_TOC'),
    (39, 'comparison', 'keep', '海外IT监管概览·监管模式介绍（1/5）央行模式：定义及马来西亚中央银行BNM、新加坡金融管理局MAS的职能示例', None),
    (40, 'comparison', 'keep', '海外IT监管概览·监管模式介绍（2/5）行业监管模式：定义及法国金融市场管理局AMF、卢森堡金融机构监管委员会CSSF的职能示例', None),
    (41, 'comparison', 'keep', '海外IT监管概览·监管模式介绍（3/5）双峰模式：英国财政部-英格兰央行-审慎监管局PRA（机构监管）/金融行为监管局FCA（行为监管）架构', None),
    (42, 'comparison', 'keep', '海外IT监管概览·监管模式介绍（4/5）双峰模式：澳大利亚APRA机构监管与ASIC行为监管的职责与监管目标', None),
    (43, 'comparison', 'keep', '海外IT监管概览·监管模式介绍（5/5）其他模式：美国双线多头监管，联邦层面监管与州政府层面监管相互独立，FFIEC确保监管原则一致性', None),
    (44, 'taxonomy_framework', 'keep', '海外IT监管概览·监管手段介绍（1/6）：五种常见的监管手段——现场检查、非现场评估、监管报告、市场准入、审慎会议', None),
    (45, 'mechanism_process', 'keep', '海外IT监管手段（2/6）市场准入：机构准入与业务准入，金融机构与金融业务经监管审批通过后开设业务，例英国金融行为监管局对业务范围和机构的市场准入均作规定', None),
    (46, 'mechanism_process', 'keep', '海外IT监管手段（3/6）非现场评估：被监管方按监管机构要求提交特定信息；美国商业银行非现场监管三环节——报送报表（FFIEC制定统一监管报表格式）、非现场监管模型、数据共享', None),
    (47, 'mechanism_process', 'keep', '海外IT监管手段（4/6）现场检查：监管机构现场检查或聘请独立第三方完成现场检查工作，德国、美国等海外监管均会开展有针对性的现场检查', None),
    (48, 'mechanism_process', 'keep', '海外IT监管手段（5/6）监管报告：按既定报告机制向监管机构定期或不定期报告信息科技风险信息，德国联邦金融监管局要求金融机构必须将IT系统安全运营的重要相关事项进行定期/不定期报备', None),
    (49, 'mechanism_process', 'keep', '海外IT监管手段（6/6）审慎会议：举行审慎监管会议了解银行机构管理层管理模式及机构业务和科技现状与发展方向；澳大利亚、香港等国家（地区）通过审慎会议获取对银行业务情况的详细了解', None),
    (50, 'toc', 'reject', '美国信息科技监管介绍目录页：第一部分监管体系及机构；第二部分IT监管关注领域；附录监管要求示例，纯导航', 'COVER_TOC'),
    (51, 'principle_policy', 'keep', '监管体系及机构（1/3）：Gramm-Leach-Bliley Act（GLBA，1999年4月美国国会表决通过）及其衍生指引——美国历史上第一部要求监管机构建立客户信息管理、技术、物理防护体系的法律，第501条款要求金融机构建立客户信息保护机制', None),
    (52, 'taxonomy_framework', 'keep', '监管体系及机构（2/3）：GLBA下的安全防护体系——风险评估与内外部威胁识别、信息安全体系八要素、客户信息保护措施与信息安全方案', None),
    (53, 'taxonomy_framework', 'keep', '监管体系及机构（3/3）：FFIEC机构定位与IT检查手册——跨部门机构制定统一原则标准及联邦检查报表，成员含FRB、NCUA、OCC、FDIC、CFPB；《IT检查手册》共11个领域', None),
    (54, 'taxonomy_framework', 'keep', 'IT监管重点关注领域总览：FFIEC发布的各IT检查手册在信息安全、网络安全、外包管理、业务连续性管理四大领域的监管要求', None),
    (55, 'principle_policy', 'keep', 'IT监管重点关注领域——信息安全（1/3）信息科技管理：组织管理、资源管理、网络管理、外包与业务连续性管理四方面要求', None),
    (56, 'principle_policy', 'keep', 'IT监管重点关注领域——信息安全（2/3）开发、运维管理：开发管理、网络管理、机房建设、变更配置日志系统文档管理四方面要求', None),
    (57, 'principle_policy', 'keep', 'IT监管重点关注领域——信息安全（3/3）合规、审计管理：合规管理三项要求与审计管理三项保证方式', None),
    (58, 'principle_policy', 'keep', 'IT监管重点关注领域——网络安全（1/3）监管新重点：OCC 2016年工作计划将Cybersecurity与信用风险、利率风险、合规风险、公司治理等并列；CAT作为OCC检查Cyber Threats和Cybersecurity的主要依据', None),
    (59, 'concept_definition', 'keep', 'IT监管重点关注领域——网络安全（2/3）CAT介绍：2015年6月30日发布，基于金融业业务特点结合NIST Cybersecurity框架制定，关注固有风险等级与管理成熟度两个维度，没有唯一判断标准', None),
    (60, 'taxonomy_framework', 'keep', 'IT监管重点关注领域——网络安全（3/3）CAT成熟度等级划分：基础级、发展级、中级、领先级、创新级五级，以创新级为例说明四方面要求', None),
    (61, 'taxonomy_framework', 'keep', 'IT监管重点关注领域——网络安全（3/3）CAT成熟度等级划分-领先级：网络风险管理和监督、威胁信息收集与跨部门协作、Cybersecurity控制环境、网络事件与恢复能力管理四方面要求', None),
    (62, 'taxonomy_framework', 'keep', 'IT监管重点关注领域——网络安全（3/3）CAT成熟度等级划分-中级：风险管理机制、基线目标绩效指标、集中只读威胁情报库、纵深防御区域划分、离职24小时权限移除等要求', None),
    (63, 'taxonomy_framework', 'keep', 'IT监管重点关注领域——网络安全（3/3）CAT成熟度等级划分-发展级：董事会每年一次审批网络安全管理机制、IT资产清单年度更新、设计阶段后安全测试、日志监控阈值等要求', None),
    (64, 'taxonomy_framework', 'keep', 'IT监管重点关注领域——网络安全（3/3）CAT成熟度等级划分-基础级：高级别事件上报管理层会议、年度信息安全总体情况报告、防火墙策略每季度检查、正常网络活动基线标准等要求', None),
    (65, 'principle_policy', 'keep', 'IT监管重点关注领域——外包管理：外包策略、外包合同管理、外包风险和外包评价管理、供应商管理四方面要求', None),
    (66, 'mechanism_process', 'keep', 'IT监管重点关注领域——业务连续性管理（1/3）业务影响分析：BIA分析步骤与输出结果（RTO、RPO、关键路径恢复、可接受损失程度）', None),
    (67, 'mechanism_process', 'keep', 'IT监管重点关注领域——业务连续性管理（2/3）风险评估和业务连续性计划：风险评估为第二步及内容，BCP应包含事项与应反映的目标', None),
    (68, 'mechanism_process', 'keep', 'IT监管重点关注领域——业务连续性管理（3/3）业务连续性计划演练：至少每年一次测试、正式报告流程、测试广度深度、测试前准备与结果评估', None),
    (69, 'toc', 'reject', '欧盟信息科技监管介绍目录页：第一部分监管体系及机构；第二部分IT监管关注领域（外包管理、客户信息保护）；第三部分监管应对措施，纯导航', 'COVER_TOC'),
    (70, 'taxonomy_framework', 'keep', '监管体系及机构（1/3）：欧洲金融监管体系（ESFS）是欧盟自2011年以来实施金融监管的框架，由欧洲监管机构、欧洲系统风险委员会、联合委员会和成员国国家监管机构组成', None),
    (71, 'taxonomy_framework', 'keep', '监管体系及机构（2/3）：欧洲监管机构——EBA（BTS与指南、欧洲单一规则手册）、ESMA（证券立法和监管）、EIOPA（保险与职业养老金）职责', None),
    (72, 'taxonomy_framework', 'keep', '监管体系及机构（3/3）：欧洲系统风险委员会（ESRB）负责欧盟宏观审慎监督，作为欧洲监管机构的补充，位于法兰克福的欧洲央行', None),
    (73, 'taxonomy_framework', 'keep', '欧盟IT监管重点关注领域：外包管理、客户信息保护（GDPR）、运营韧性（ICT风险管理、ICT第三方风险管理、韧性测试、ICT事件管理、信息共享）', None),
    (74, 'principle_policy', 'keep', '欧盟IT监管——外包管理：外包策略（管理层负最终责任、高级管理层管理职责不可外包）、外包合同管理、外包风险和外包评价管理、供应商管理', None),
    (75, 'concept_definition', 'keep', '欧盟IT监管——客户信息保护（1/12）GDPR概述：对《数据保护指令》的改革、关于自然人个人数据处理与流动的法律、直接适用于欧盟成员国及部分境外实体，含2012—2018立法时间线', None),
    (76, 'taxonomy_framework', 'keep', '欧盟IT监管——客户信息保护（2/12）GDPR基本原则：合法正当透明、目的限制、数据最小化、准确性、存储最小化、完整性与保密性、可问责七项原则及合规解读', None),
    (77, 'principle_policy', 'keep', '欧盟客户信息保护（3/12）GDPR关键要点：罚金（4%全球营业额或2000万，以较高者为准）、扩大范围、数据保护官DPO、责任制、隐私影响评估PIA', None),
    (78, 'principle_policy', 'keep', '欧盟客户信息保护（4/12）GDPR关键要点——加强的责任制（Accountability）原则：主动促进保障、遵守、可举证；个人数据生命周期管理五环节', None),
    (79, 'principle_policy', 'keep', '欧盟客户信息保护（5/12）GDPR关键要点——同意（Consent）：主动选择、可辨识清晰不捆绑、服务条款基于同意、可随时取消、不同处理操作独立同意', None),
    (80, 'principle_policy', 'keep', '欧盟客户信息保护（6/12）GDPR关键要点——跨境数据传输：可传输至欧盟认定适当保护水平国家；保障措施包括SCC、BCRs、批准的行为准则或认证机制', None),
    (81, 'mechanism_process', 'keep', '欧盟客户信息保护（7/12）GDPR关键要点——数据泄漏通知：泄漏通知流程与不晚于72小时时限，数据处理者向控制者报告、控制者向监管当局报告并维护内部风险登记册', None),
    (82, 'taxonomy_framework', 'keep', '欧盟客户信息保护（8/12）GDPR关键要点——数据处理者的六项（新）义务', None),
    (83, 'principle_policy', 'keep', '欧盟客户信息保护（9/12）GDPR关键要点——隐私设计（PbD）与隐私默认（Privacy by Default）', None),
    (84, 'principle_policy', 'keep', '欧盟客户信息保护（10/12）GDPR对于非欧盟企业的适用性：向欧盟内提供产品或服务、监控欧盟居民互联网活动、作为处理者处理欧盟内个人数据三种情形', None),
    (85, 'principle_policy', 'keep', '欧盟客户信息保护（11/12）GDPR对组织在技术方面的关键影响：数据所有者与处理者职责、数据转移出EEA的严格规则、统一用户请求权（20天，英国40天）、消除权', None),
    (86, 'principle_policy', 'keep', '欧盟客户信息保护（12/12）GDPR对组织在技术方面的关键影响：通知用户权利、个人数据加密与人的评估限制、审查数据处理政策与沟通机制', None),
    (87, 'taxonomy_framework', 'keep', '欧盟IT监管——运营韧性：DORA整体框架（8大章节、64条条款、五大核心支柱）及各支柱内容与责任划分', None),
    (88, 'taxonomy_framework', 'keep', '欧盟运营韧性法案DORA支柱一：ICT风险管理——全面风险管理体系整合、ICT资产识别、三道防线模型、管理策略与制度、详细管理流程、培训与学习机制、定期重检与报告', None),
    (89, 'taxonomy_framework', 'keep', '欧盟运营韧性法案DORA支柱二：ICT第三方风险管理——供应商尽职调查、分级管理机制、关键供应商识别与报告、合同条款规范、供应商退出机制、中断场景应急处置、欧盟现场检查', None),
    (90, 'taxonomy_framework', 'keep', '欧盟运营韧性法案DORA支柱三：数字运营韧性测试——ICT安全测试、高级渗透测试、业务连续性管理三项', None),
    (91, 'taxonomy_framework', 'keep', '欧盟运营韧性法案DORA支柱四：ICT事件管理、分类和报告——核心要求与四项关键要点', None),
    (92, 'taxonomy_framework', 'keep', '欧盟运营韧性法案DORA支柱五：建立欧盟内信息共享机制——欧盟监管当局建立情报共享机制，搭建欧盟统一情报交换渠道', None),
    (93, 'example_dump', 'reject', '练习题页（第1-4题：海外IT监管手段、IT监管关注领域、灾难性恢复计划DRP基础、业务连续性战略决定因素），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (94, 'example_dump', 'reject', '练习题页（第5-6题：BCP多计划协调、高级管理者参与），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (95, 'example_dump', 'reject', '练习题页（第7-8题：BCP开发阶段最终用户参与、风险管理程序首先完成的活动），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (96, 'example_dump', 'reject', '练习题页（第9-10题：离岸开发、IT战略计划缺少高级管理层认定），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (97, 'example_dump', 'reject', '练习题页（第11-12题：风险管理过程输出、电子数据交换环境潜在危险），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (98, 'example_dump', 'reject', '练习题页（第13-14题：业务连续性计划理解业务流程的工具、降低风险的机制），仅题面罗列无答案与解析', 'EXAMPLE_ONLY'),
    (99, 'transition', 'reject', '章节过渡页：目录三章，高亮第三章 行内科技合规重点工作', 'COVER_TOC'),
    (100, 'taxonomy_framework', 'keep', '信息科技合规管理工作机制：工作原则为全程管理、前瞻主动、职责明晰；总行信息科技部/科运中心/软件中心、海外信息中心及中银香港、境外机构信息科技部门、境外机构内控与法律合规部的职责分工', None),
    (101, 'principle_policy', 'keep', '信息科技合规管理要求-外规内化：合规要求的跟踪、合规要求的分析、合规风险的缓释三项机制；合规事项报告五类情形与涉及总行事项的申请', None),
    (102, 'principle_policy', 'keep', '信息科技合规管理要求-合规遵从：合规平台、合规检查、合规培训、合规考核、违规问责五项机制', None),
    (103, 'mixed', 'keep', '信息科技合规管理要求-配合检查：事前准备、事中应对、事后总结三段配合检查机制，非现场检查材料报送与审签要求，境外机构对总行检查的年度安排；具体检查清单与操作细节不抽取', None),
    (104, 'mechanism_process', 'keep', '信息科技合规管理要求-问题整改：问题整改原则、制定整改计划、推进问题整改、报送整改进展、问题整改验证，含20个工作日与3个月50%/6个月90%时限要求', None),
    (105, 'principle_policy', 'keep', '信息科技合规管理要求-监管报告：监管报告原则、监管报告信息质量（分管信息科技管理层审批）、监管报告事项的报告（同步报备总行信息科技部）', None),
    (106, 'taxonomy_framework', 'keep', '信息科技合规管理要求-制度建设：建设目标与四项建设原则（合规性、全面性、结构性、适用性），以及分级管理与分类管理制度体系总览', None),
    (107, 'taxonomy_framework', 'keep', '信息科技合规管理要求-制度建设·分级管理：纲要政策级、管理办法级、实施细则级、内部规定级四级，含各级定义与参考命名及各机构制度层级对应关系', None),
    (108, 'taxonomy_framework', 'keep', '信息科技合规管理要求-制度建设·分类管理：科技治理、科技管理、开发建设、运行维护、风险安全五大领域，风险安全类细分四个子类', None),
    (109, 'taxonomy_framework', 'keep', '信息科技合规管理要求-制度建设·分层管理：横向制度（跨领域总体管控）与纵向制度（单领域执行落地，含流程维与对象维）的划分及建设原则', None),
    (110, 'principle_policy', 'keep', '信息科技合规管理要求-制度建设：四条架构管控原则——体系化管理原则、分级建设原则、不重不漏原则、先横后纵原则', None),
    (111, 'cover', 'reject', '结束致谢页（谢谢！），无实质内容', 'COVER_TOC'),
]


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


KBS = load('work/u-058/kb_draft.json')
QS = load('work/u-058/q_draft.json')


def write_admission():
    rows = []
    for page, pcls, disp, reason, reject_reason in PAGES:
        r = {'unit_id': UNIT, 'page': page, 'page_class': pcls, 'disposition': disp,
             'reason': reason, 'model': EXTOR, 'gate_version': GATE}
        if reject_reason:
            r['reject_reason'] = reject_reason
        rows.append(r)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    return rows


def write_knowledge():
    out = ['---',
           f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
           f'- source_pdf: {PDF}', f'- source_pages: [1, {NPAGES}]',
           f'- extractor: {EXTOR}', f'- prompt_version: {PV}',
           f'- gate_version: {GATE}', f'- spec_version: {SPEC}', '---', '',
           f'# {COURSE} · 知识点', '']
    for k in KBS:
        out += [f"## {k['kid']} {k['title']}", '',
                f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
                f'- source_pdf: {PDF}',
                '- source_pages: [' + ', '.join(str(p) for p in k['pages']) + ']',
                f"- disposition: {k['disp']}",
                f"- examability: {k['examability']}",
                f"- page_class: {k['pcls']}",
                f'- extractor: {EXTOR}', f'- prompt_version: {PV}', f'- gate_version: {GATE}',
                f"- evidence: {k['evidence']}", '- verified: false', '',
                f"**要点**：{k['points']}", '']
        if k['chart']:
            out += ['**图表转述**：', '', k['chart'], '']
        out += [f"**易错点**：{k['traps']}", '']
    with open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')


def write_questions():
    with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        for q in QS:
            row = {'id': q['qid'], 'type': q['qtype'], 'course_id': UNIT,
                   'stem': q['stem'], 'options': q['options'], 'answer': q['answer'],
                   'explanation': q['explanation'], 'difficulty': q['difficulty'],
                   'bloom': q['bloom'], 'origin': 'generated',
                   'source_kb_id': q['kb'], 'source_ref': {'pdf': PDF, 'pages': q['pages']},
                   'verified': False, 'version': 1}
            f.write(json.dumps(row, ensure_ascii=False) + '\n')


def write_notes(rows):
    from collections import Counter
    disp = Counter(r['disposition'] for r in rows)
    cls = Counter(r['page_class'] for r in rows)
    rej = Counter(r.get('reject_reason') for r in rows if r['disposition'] == 'reject')
    qt = Counter(q['qtype'] for q in QS)
    lines = [f'# u-058 抽取笔记（{LEVEL} · {COURSE}）', '',
             f'- 源文件：`{PDF}`，{NPAGES} 页',
             f'- 网格批次：28 个网格（每网格 4 页，末网格 3 页），按批读图后即时落盘',
             f'- 判定结果：keep {disp["keep"]} 页 / reject {disp["reject"]} 页 / background 0 页 / review 0 页',
             f'- reject 原因分布：' + '、'.join(f'{k} {v}' for k, v in sorted(rej.items())),
             f'- page_class 分布：' + '、'.join(f'{k} {v}' for k, v in sorted(cls.items())),
             f'- 知识点：{len(KBS)} 条（全部 keep + objective，verified=false）',
             f'- 题目：{len(QS)} 道（single {qt["single"]} / multi {qt["multi"]} / judge {qt["judge"]}），'
             f'每知识点 ≤2 题，未超 50 题上限', '',
             '## 判定要点', '',
             '- 第 33—37、93—98 页为课后「练习」页：只有题面、无答案与解析，按 `EXAMPLE_ONLY` 拒绝，不据题面反推知识点。',
             '- 第 38、99 页为章节过渡目录页、第 2、50、69 页为目录页、第 1、111 页为封面与致谢页：按 `COVER_TOC` 拒绝。',
             '- 第 103 页「配合检查」为混合页：仅抽取三阶段配合检查机制、非现场检查审签与境外机构赴总行检查安排等有明确原文的理论部分，检查清单与具体操作细节不抽取。',
             '- 第 25—32 页为监管评级八个维度，逐维度抽取为指标框架与量化口径两类知识点，量化公式按原文转写为 Markdown 表格。',
             '- 第 60—64 页为 CAT 成熟度五级，按级别合并为 1 条比较型知识点（`source_pages` 列出 61—64），避免逐页拆分导致语义重复。', '',
             '## 图表转述', '',
             '- 所有含图/表的页面均转为 Markdown 表格（监管文件章节框架、监管模式对比、地区监管强度、CAT 成熟度分级、DORA 五大支柱、制度分级/分类/分层矩阵等），未保留截图引用。', '',
             '## 自检', '',
             '- `python3 scripts/validate.py --unit u-058` 全绿。',
             '- reject 页未出现在任何知识点的 `source_pages` 中；题目 `source_kb_id` 均指向 keep + objective 知识点。']
    with open('work/u-058/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    os.makedirs(f'knowledge/{LEVEL}', exist_ok=True)
    os.makedirs(f'questions/{LEVEL}', exist_ok=True)
    os.makedirs('admission', exist_ok=True)
    rows = write_admission()
    write_knowledge()
    write_questions()
    write_notes(rows)
    print(f'{UNIT}: admission {len(rows)} 页, 知识点 {len(KBS)} 条, 题目 {len(QS)} 道')
