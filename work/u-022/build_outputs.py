#!/usr/bin/env python3
"""u-022（初级/27-安全开发培训课程，40页）产出构建脚本。
内容来源：对 work/u-022/grids/grid01..10.jpg 的逐页视觉判定与关键点位陈述抽取。
运行：python3 work/u-022/build_outputs.py
产出：admission/u-022.jsonl、knowledge/初级/u-022.md、questions/初级/u-022.jsonl、work/u-022/notes.md
"""
import json, os
from collections import Counter

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-022'
LEVEL = '初级'
COURSE = '安全开发培训课程'
PDF = 'pdfs/初级/27-安全开发培训课程.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'

DATA = {
 "admission": [
  {
   "unit_id": "u-022",
   "page": 1,
   "page_class": "cover",
   "disposition": "reject",
   "reason": "封面页（互联网安全开发培训，中国银行软件中心）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0",
   "reject_reason": "COVER_TOC"
  },
  {
   "unit_id": "u-022",
   "page": 2,
   "page_class": "toc",
   "disposition": "reject",
   "reason": "目录页（三章：常见互联网攻击与防护措施/常见安全编码反例/总行安全开发能力介绍）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0",
   "reject_reason": "COVER_TOC"
  },
  {
   "unit_id": "u-022",
   "page": 3,
   "page_class": "transition",
   "disposition": "reject",
   "reason": "第一章过渡页（01 常见互联网攻击与防护措施）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0",
   "reject_reason": "COVER_TOC"
  },
  {
   "unit_id": "u-022",
   "page": 4,
   "page_class": "taxonomy_framework",
   "disposition": "keep",
   "reason": "常见互联网攻击类型分类：WEB应用攻击/网络层攻击/网络爬虫/代码与内容攻击/身份与访问攻击/短信轰炸",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 5,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "SQL注入定义、本质（用户可控输入+字符串拼接SQL+缺乏输入验证）与常见攻击场景",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 6,
   "page_class": "example_dump",
   "disposition": "reject",
   "reason": "SQL注入攻击示例步骤（正常请求/恶意输入/被攻击查询/更深层攻击），单纯示例演示",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0",
   "reject_reason": "EXAMPLE_ONLY"
  },
  {
   "unit_id": "u-022",
   "page": 7,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "SQL注入防护措施：预编译语句、输入过滤与转义、Web应用防火墙、最小权限原则",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 8,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "XSS跨站脚本攻击定义、常见场景与攻击流程（存储型脚本在受害者浏览器执行窃取凭证）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 9,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "XSS防护措施：输入内容过滤、输出内容编码、Cookie保护HttpOnly、安全开发框架、CSP",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 10,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "CSRF跨站请求伪造定义与攻击三个必要条件（漏洞存在/用户已登录/诱导触发）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 11,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "CSRF防护措施：添加验证码、交易中包含随机数、验证交易来源（Referer）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 12,
   "page_class": "taxonomy_framework",
   "disposition": "keep",
   "reason": "DDoS分布式拒绝服务攻击定义与三大类型（应用层攻击/网络层攻击/混合攻击）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 13,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "DDoS防护措施：使用CDN网络、部署防火墙、人机验证",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 14,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "MITM中间人攻击定义、常见类型（WiFi仿冒/DNS欺骗/SSL劫持）与防护措施（HTTPS证书校验/敏感数据加密）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 15,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "网络爬虫定义、主要技术手段（伪造报文请求/模拟用户浏览器行为）与防护措施",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 16,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "逆向工程定义、主要技术手段（静态分析/动态分析）与防护措施（代码加固/代码混淆）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 17,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "网页篡改定义、常见场景与防护措施（文件哈希校验/核心文件只读保护/开启篡改自动恢复）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 18,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "身份与访问攻击：弱口令爆破与凭证填充的定义及防护措施",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 19,
   "page_class": "concept_definition",
   "disposition": "keep",
   "reason": "短信轰炸定义、常见场景与防护措施（图形验证码/限制发送频率）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 20,
   "page_class": "transition",
   "disposition": "reject",
   "reason": "第二章过渡页（02 常见安全编码反例）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0",
   "reject_reason": "COVER_TOC"
  },
  {
   "unit_id": "u-022",
   "page": 21,
   "page_class": "taxonomy_framework",
   "disposition": "keep",
   "reason": "常见安全编码反例四大类：认证与授权/文件操作/信息泄露/接口与逻辑",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 22,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "认证与授权反例-硬编码密码：反例场景、原理分析与修正原则",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 23,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "认证与授权反例-弱加密算法：MD5/DES缺陷、原理分析与修正原则",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 24,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "认证与授权反例-垂直越权：反例场景、原理分析与修正原则（RBAC角色校验）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 25,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "认证与授权反例-水平越权：反例场景、原理分析与修正原则（服务端Session取用户身份）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 26,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "认证与授权反例-会话管理不当：SessionID不更新风险、原理分析与修正原则",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 27,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "文件操作反例-文件上传绕过：反例场景、原理分析与修正原则（白名单/文件头魔数/MIME校验）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 28,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "文件操作反例-路径遍历：反例场景、原理分析与修正原则（过滤特殊字符/限制安全目录）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 29,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "信息泄露反例-明文传输敏感数据：反例场景、原理分析与修正原则",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 30,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "信息泄露反例-程序注释与日志：反例场景、原理分析与修正原则",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 31,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "信息泄露反例-源码、执行码：.svn/.git源码泄露与移动端未做代码加固混淆的修正原则",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 32,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "接口与逻辑反例-重定向未校验：反例场景、原理分析与修正原则（白名单校验）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 33,
   "page_class": "transition",
   "disposition": "reject",
   "reason": "第三章过渡页（03 总行安全开发能力介绍）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0",
   "reject_reason": "COVER_TOC"
  },
  {
   "unit_id": "u-022",
   "page": 34,
   "page_class": "taxonomy_framework",
   "disposition": "keep",
   "reason": "总行安全开发能力介绍：客户端/输入/通讯/源码四类安全防护能力及对应能力项",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 35,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "客户端安全-移动应用安全监测平台：防护原理四环节（客户端探针/服务端分析/前端拦截/风控预警）与适用场景（平台架构图细节不抽取）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 36,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "输入安全-密码输入安全控件：一次一密与混合加密解密流程（详细步骤与架构图细节不抽取）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 37,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "输入安全-自定义键盘：防护原理四项（敏感信息本地留存/防键盘记录器/防输入法劫持/防剪贴板窃取）与适用场景",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 38,
   "page_class": "mechanism_process",
   "disposition": "keep",
   "reason": "通讯安全-防篡改、防泄露：基于国密SM4/SM2/SM3的全链路密文、防篡改、身份可信、密钥安全、自主可控五项原理",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 39,
   "page_class": "mixed",
   "disposition": "keep",
   "reason": "源码安全-源码安全扫描与应用安全加固：覆盖语言与加固防护的攻击手段（工具界面截图属操作/界面，不抽取）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0"
  },
  {
   "unit_id": "u-022",
   "page": 40,
   "page_class": "cover",
   "disposition": "reject",
   "reason": "结束页（谢谢您的聆听）",
   "model": "DeepSeek-V4.1-Flash(VLM)",
   "gate_version": "admission-gate-v1.0",
   "reject_reason": "COVER_TOC"
  }
 ],
 "kb": [
  {
   "kid": "kb-u-022-001",
   "title": "常见互联网攻击类型分类",
   "pages": [
    4
   ],
   "pcls": "taxonomy_framework",
   "disp": "keep",
   "examability": "objective",
   "points": "互联网常见攻击可归为六大类：①WEB应用攻击（SQL注入、XSS跨站、CSRF）；②网络层攻击（DDoS分布式拒绝服务、MITM中间人）；③网络爬虫；④代码与内容攻击（逆向工程、网页篡改）；⑤身份与访问攻击（弱口令爆破、凭证填充）；⑥短信轰炸。分类按攻击作用对象与手段划分，是后续各类攻击防护措施的总体框架。",
   "chart": "| 攻击类型 | 包含的具体攻击 |\n| --- | --- |\n| WEB应用攻击 | SQL注入、XSS跨站、CSRF |\n| 网络层攻击 | DDoS分布式拒绝服务、MITM中间人 |\n| 网络爬虫 | 网络爬虫 |\n| 代码与内容攻击 | 逆向工程、网页篡改 |\n| 身份与访问攻击 | 弱口令爆破、凭证填充 |\n| 短信轰炸 | 短信轰炸 |",
   "traps": "SQL注入/XSS/CSRF属WEB应用攻击；DDoS/MITM属网络层攻击；逆向工程、网页篡改属代码与内容攻击；弱口令爆破、凭证填充属身份与访问攻击。",
   "evidence": "第4页\"常见的互联网攻击类型\"：六个分类框及各自包含的攻击手段。"
  },
  {
   "kid": "kb-u-022-002",
   "title": "SQL注入攻击定义、本质与常见场景",
   "pages": [
    5
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "SQL注入是一类通过向应用程序输入端口注入恶意SQL指令，使服务器在执行查询时被迫执行攻击者构造的SQL语句的攻击方式。其本质是：用户可控输入 + 字符串拼接SQL + 缺乏输入验证。常见攻击场景：电商网站商品搜索（通过搜索框注入查询数据库）、用户登录页面（绕过密码验证登录系统）、后台管理系统登录页（获取管理员权限）。",
   "chart": "| 要素 | 说明 |\n| --- | --- |\n| 定义 | 向应用程序输入端注入恶意SQL指令，使服务器执行攻击者构造的SQL语句 |\n| 本质 | 用户可控输入 + 字符串拼接SQL + 缺乏输入验证 |\n| 常见场景 | 商品搜索注入查询数据库；登录页绕过密码验证；后台登录页获取管理员权限 |",
   "traps": "SQL注入的本质三要素必须同时具备：用户可控输入、字符串拼接SQL、缺乏输入验证；防护核心是阻止用户输入的数据被当作SQL语句执行。",
   "evidence": "第5页\"WEB应用攻击--SQL注入攻击\"：定义、本质框及常见攻击场景三条。"
  },
  {
   "kid": "kb-u-022-003",
   "title": "SQL注入防护措施",
   "pages": [
    7
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "SQL注入防护总体原则：阻止用户输入的数据被当作SQL语句执行。四项措施：①采用预编译语句——将SQL语句的\"结构\"和\"数据\"分离，先定义SQL语句模板，再将用户输入的数据作为\"参数\"传入，避免数据被当作SQL语句执行，如Java的prepareStatement；②输入过滤与转义——对用户输入的数据进行过滤，过滤掉SQL语句中的特殊字符，或对特殊字符进行转义；③部署Web应用防火墙——拦截常见的SQL注入Payload（如' or 1=1 --）对未做预编译、过滤的系统进行兜底防御；④遵循最小权限原则——后台数据库账号设置最小权限，即使发生SQL注入，攻击者也无法执行高危操作，降低漏洞带来的危害。",
   "chart": "| 措施 | 要点 |\n| --- | --- |\n| 采用预编译语句 | SQL结构与数据分离，先定义模板再传入参数，如Java的prepareStatement |\n| 输入过滤与转义 | 过滤SQL特殊字符或对其转义 |\n| 部署Web应用防火墙 | 拦截常见SQL注入Payload（如' or 1=1 --） |\n| 遵循最小权限原则 | 数据库账号最小权限，限制注入后的高危操作 |",
   "traps": "预编译语句的核心是\"结构与数据分离\"，而非简单黑名单过滤；最小权限原则是降低危害而非阻止注入；WAF属于兜底防御。",
   "evidence": "第7页\"SQL注入攻击-防护措施\"：四项措施图示与说明。"
  },
  {
   "kid": "kb-u-022-004",
   "title": "XSS跨站脚本攻击定义、场景与流程",
   "pages": [
    8
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "XSS是指攻击者向网页注入恶意脚本（通常是JavaScript），当受害者打开被注入的页面时，这些脚本在受害者的浏览器执行，从而窃取凭证、篡改页面、劫持会话等。常见场景：重灾区为评论区、留言区等用户互动场景；针对型包括站内信、即时通讯、私信、意见反馈；风险场景包括搜索框、当前目录、图片属性等。攻击流程：攻击者发送恶意代码→网站服务器将其存入数据库→正常用户访问页面→浏览器渲染页面并执行js脚本→用户数据被窃取至攻击者服务器。",
   "chart": "| 环节 | 说明 |\n| --- | --- |\n| 定义 | 向网页注入恶意脚本（通常JavaScript），在受害者浏览器执行，窃取凭证/篡改页面/劫持会话 |\n| 常见场景 | 评论区、留言区等互动场景；站内信、即时通讯、私信、意见反馈；搜索框、当前目录、图片属性 |\n| 攻击流程 | 1发送恶意代码→2存入数据库→3用户访问页面→4浏览器渲染并执行js→5用户数据窃取至攻击者服务器 |",
   "traps": "XSS恶意脚本在受害者浏览器（客户端）执行，而非服务器端执行；典型窃取对象为Cookie等用户凭证。",
   "evidence": "第8页\"WEB应用攻击--XSS跨站脚本攻击\"：定义、常见场景与攻击流程示意图。"
  },
  {
   "kid": "kb-u-022-005",
   "title": "XSS跨站脚本攻击防护措施",
   "pages": [
    9
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "XSS防护总体原则：不能无条件信任用户输入。五项措施：①输入内容过滤——设置黑白名单，过滤<、>、script、onerror等危险字符/关键词；②输出内容编码——后端对输出内容进行HTML实体编码，将<转为&lt;、>转为&gt;；③Cookie保护——设置Cookie的HttpOnly=true，禁止JavaScript读取Cookie；④使用成熟、安全的开发框架——使用React、Vue等框架的自动转义特性，从源码上杜绝XSS攻击；⑤启用内容安全策略（CSP）——限制网页可加载的资源来源，阻止恶意脚本、第三方非法资源运行。",
   "chart": "| 措施 | 要点 |\n| --- | --- |\n| 输入内容过滤 | 设置黑白名单，过滤<、>、script、onerror等危险字符/关键词 |\n| 输出内容编码 | 后端HTML实体编码，<转&lt;、>转&gt; |\n| Cookie保护 | 设置Cookie的HttpOnly=true，禁止JavaScript读取Cookie |\n| 使用成熟安全开发框架 | React、Vue等自动转义特性，从源码杜绝XSS |\n| 启用内容安全策略CSP | 限制网页可加载资源来源，阻止恶意脚本与第三方非法资源运行 |",
   "traps": "HttpOnly防的是JavaScript读取Cookie，不是加密Cookie；输出编码是HTML实体编码；CSP限制资源加载来源；输入过滤与输出编码是两道不同环节。",
   "evidence": "第9页\"XSS跨站脚本攻击-防护措施\"：五项措施图示与说明。"
  },
  {
   "kid": "kb-u-022-006",
   "title": "CSRF跨站请求伪造定义与攻击必要条件",
   "pages": [
    10
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "CSRF是指攻击者诱导受害者进入第三方网站，在受害者不知情的情况下，以受害者的身份向目标网站发送恶意请求。攻击三个必要条件：①漏洞存在——目标网站有可被预测和伪造的敏感操作请求；②用户已登录——受害者已登录目标网站，浏览器中存有Cookie；③诱导触发——受害者访问了攻击者构造的恶意页面或链接。典型过程：用户正常访问网站A→浏览器缓存A的Cookie→未退出A的情况下访问恶意网站B→B诱导用户向A发送请求→黑客模拟用户使用Cookie发起转账等敏感请求。",
   "chart": "| 必要条件 | 说明 |\n| --- | --- |\n| 01 漏洞存在 | 目标网站有可被预测和伪造的敏感操作请求 |\n| 02 用户已登录 | 受害者已登录目标网站，浏览器中存有Cookie |\n| 03 诱导触发 | 受害者访问了攻击者构造的恶意页面或链接 |",
   "traps": "CSRF是\"以受害者身份向目标网站发送请求\"，利用的是浏览器自动携带Cookie；与XSS注入脚本不同，CSRF不要求注入恶意脚本。",
   "evidence": "第10页\"WEB应用攻击--CSRF跨站请求伪造\"：定义、攻击三个必要条件框与流程图。"
  },
  {
   "kid": "kb-u-022-007",
   "title": "CSRF跨站请求伪造防护措施",
   "pages": [
    11
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "CSRF防护总体思路：让服务器有能力区分\"用户本意的请求\"和\"攻击者伪造的请求\"。三项措施：①添加验证码——在关键交易中添加短信验证码，强制用户必须与应用进行交互，才能完成最终请求；②交易中包含随机数——在请求中添加随机数，使攻击者无法预测、伪造用户请求；③验证交易来源——浏览器发起请求时会自动带上网站来源，验证HTTP Referer，只接收特定来源的请求。",
   "chart": "| 措施 | 要点 |\n| --- | --- |\n| 添加验证码 | 关键交易加短信验证码，强制用户与应用交互才能完成请求 |\n| 交易中包含随机数 | 请求中加入随机数，使攻击者无法预测、伪造用户请求 |\n| 验证交易来源 | 浏览器自动带来源，验证HTTP Referer，只接收特定来源请求 |",
   "traps": "验证交易来源依据的是HTTP Referer；随机数防伪造，验证码强制人工交互；三者都是让服务器区分用户本意请求与伪造请求。",
   "evidence": "第11页\"CSRF跨站请求伪造-防护措施\"：三项措施图示与说明。"
  },
  {
   "kid": "kb-u-022-008",
   "title": "DDoS分布式拒绝服务攻击定义与三大类型",
   "pages": [
    12
   ],
   "pcls": "taxonomy_framework",
   "disp": "keep",
   "examability": "objective",
   "points": "DDoS攻击是通过大规模互联网流量淹没目标服务器，以破坏目标服务器、服务或网络正常流量的恶意行为（可类比为高速公路上发生交通堵塞，妨碍正常车辆抵达目的地）。DDoS攻击三大类型：①应用程序层攻击——攻击HTTP服务层，难以区分恶意流量和合法流量；②网络层攻击——耗尽目标网络带宽与连接数，是最常见的DDoS类型；③混合攻击——同时发起多种攻击，防御难度更高。",
   "chart": "| 类型 | 说明 |\n| --- | --- |\n| 应用程序层攻击 | 攻击HTTP服务层，难以区分恶意流量和合法流量 |\n| 网络层攻击 | 耗尽目标网络带宽与连接数，最常见的DDoS类型 |\n| 混合攻击 | 同时发起多种攻击，防御难度更高 |",
   "traps": "网络层攻击是最常见的DDoS类型（耗尽带宽与连接数）；应用层攻击针对HTTP服务层；混合攻击防御难度更高。",
   "evidence": "第12页\"网络层攻击--DDoS分布式拒绝服务攻击\"：定义、比喻与DDoS攻击三大类型框。"
  },
  {
   "kid": "kb-u-022-009",
   "title": "DDoS防护措施",
   "pages": [
    13
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "DDoS防护三项措施：①使用CDN网络——使用CDN网络可以有效提升应用抗压能力，让服务不被大流量冲垮；②部署防火墙——防火墙基于规则引擎与AI模型，识别恶意请求、接口滥用、过滤非法TCP/HTTP/HTTPS流量；③人机验证——通过滑块验证码、JS浏览器校验、Cookie校验等方式，区分机器人攻击与正常用户访问，拦截自动化攻击请求。",
   "chart": "| 措施 | 要点 |\n| --- | --- |\n| 使用CDN网络 | 有效提升应用抗压能力，让服务不被大流量冲垮 |\n| 部署防火墙 | 基于规则引擎与AI模型识别恶意请求、接口滥用，过滤非法TCP/HTTP/HTTPS流量 |\n| 人机验证 | 滑块验证码、JS浏览器校验、Cookie校验，区分机器人攻击与正常用户访问 |",
   "traps": "人机验证区分机器人与正常用户；防火墙基于规则引擎与AI模型识别恶意请求；CDN提升抗压能力。",
   "evidence": "第13页\"DDoS分布式拒绝服务攻击-防护措施\"：三项措施框。"
  },
  {
   "kid": "kb-u-022-010",
   "title": "MITM中间人攻击定义、类型与防护",
   "pages": [
    14
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "MITM中间人攻击是攻击者作为中间人，劫持通信双方会话并操纵通信过程，而通信双方并不知情，从而达到窃取信息或冒充访问的目的；常用于窃取用户登录凭据、邮件、银行账户等，对网银、网游、网上交易等具有极大破坏性。常见类型：①WiFi仿冒——创建与合法公共热点同名的虚假热点，控制用户全部网络流量；②DNS欺骗——伪造DNS响应包，将合法域名解析到恶意IP地址；③SSL劫持——伪造服务器证书，解密HTTPS流量窃取数据。防护措施：①HTTPS证书校验——使用HTTPS且强制校验证书，在前端代码中校验服务端证书的合法性，避免伪造证书；②敏感数据加密——应用程序自身对敏感数据（如密码、用户信息）进行额外加密，避免依赖HTTPS的单一防护。",
   "chart": "| 攻击类型 | 说明 |\n| --- | --- |\n| WiFi仿冒 | 创建与合法公共热点同名的虚假热点，控制用户全部网络流量 |\n| DNS欺骗 | 伪造DNS响应包，将合法域名解析到恶意IP地址 |\n| SSL劫持 | 伪造服务器证书，解密HTTPS流量窃取数据 |\n\n| 防护措施 | 要点 |\n| --- | --- |\n| HTTPS证书校验 | 使用HTTPS且强制校验证书，前端代码校验服务端证书合法性 |\n| 敏感数据加密 | 应用自身对密码、用户信息等敏感数据额外加密，不依赖HTTPS单一防护 |",
   "traps": "SSL劫持是伪造服务器证书解密HTTPS流量；DNS欺骗是把合法域名解析到恶意IP；敏感数据加密强调应用自身额外加密，避免依赖HTTPS单一防护。",
   "evidence": "第14页\"网络层攻击--MITM中间人攻击\"：定义、常见类型三类、防护措施两项。"
  },
  {
   "kid": "kb-u-022-011",
   "title": "网络爬虫定义、技术手段与防护",
   "pages": [
    15
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "网络爬虫是一种自动化程序，用于批量抓取网页或接口的内容并提取有用信息。主要技术手段：①伪造报文请求——攻击者分析掌握报文结构和特征后，构造报文发起请求；②模拟用户浏览器行为——通过自动化程序操作浏览器或模拟器发起访问。防护措施（区分真实用户请求和爬虫请求）：①网络层限流——爬虫通常具备高频访问的特点，网络层监测异常流量后封禁IP；②应用层报文防护——应用层实现报文加密、防篡改、防重放功能，使交易无法伪造；③增加人机交互——关键交易增加验证码、短信、滑块等人机交互环节。",
   "chart": "| 类别 | 要点 |\n| --- | --- |\n| 技术手段-伪造报文请求 | 分析掌握报文结构和特征后构造报文发起请求 |\n| 技术手段-模拟用户浏览器行为 | 自动化程序操作浏览器或模拟器发起访问 |\n| 防护-网络层限流 | 爬虫高频访问，网络层监测异常流量后封禁IP |\n| 防护-应用层报文防护 | 报文加密、防篡改、防重放，使交易无法伪造 |\n| 防护-增加人机交互 | 关键交易增加验证码、短信、滑块等人机交互环节 |",
   "traps": "爬虫防护分为网络层限流与应用层报文防护；应用层报文防护的要点是加密、防篡改、防重放；网络层限流主要依据高频访问特征。",
   "evidence": "第15页\"网络爬虫\"：定义、主要技术手段两项与防护措施三项。"
  },
  {
   "kid": "kb-u-022-012",
   "title": "逆向工程定义、技术手段与防护",
   "pages": [
    16
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "逆向工程是指将编译后的二进制代码还原为更容易理解的高级代码或中间表示形式，以便研究其功能、发现潜在的漏洞等。主要技术手段：①静态分析——使用反编译工具将执行码转换为可读代码，静态分析其结构和逻辑；②动态分析——在调试环境中执行目标程序，并使用调试工具监控其运行时的行为，动态分析可以帮助理解程序在不同输入下的行为，并找出特定的执行路径。防护措施：①代码加固——代码加固是给代码加防护锁，禁止调试篡改、防破解、防乱用；②代码混淆——把代码改名、打乱排版，即使代码被获取的情况下，让人看不懂源码逻辑。",
   "chart": "| 类别 | 要点 |\n| --- | --- |\n| 技术手段-静态分析 | 反编译工具将执行码转换为可读代码，分析结构和逻辑 |\n| 技术手段-动态分析 | 在调试环境执行目标程序，用调试工具监控运行行为、找出特定执行路径 |\n| 防护-代码加固 | 给代码加防护锁，禁止调试篡改、防破解、防乱用 |\n| 防护-代码混淆 | 代码改名、打乱排版，使获取代码后难以看懂源码逻辑 |",
   "traps": "静态分析不运行程序，靠反编译工具读代码；动态分析在调试环境运行程序监控行为；代码混淆是改名打乱排版，代码加固是加防护锁禁止调试篡改。",
   "evidence": "第16页\"代码与内容攻击--逆向工程\"：定义、主要技术手段两项与防护措施两项。"
  },
  {
   "kid": "kb-u-022-013",
   "title": "网页篡改定义、场景与防护措施",
   "pages": [
    17
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "网页篡改通常是黑客通过技术手段上传了webshell（网页木马）拿到控制权限后对网站的内容及页面进行修改，比如插入违法信息、替换商业广告，损害网站声誉。常见场景：企业官方网站、政府事业单位站点、学校官网、品牌首页、资讯网站页面等。防护措施：①文件哈希校验——为核心文件生成唯一校验值，定期检测文件是否被篡改、替换；②核心文件只读保护——设置核心页面、代码、配置等文件为只读权限，禁止随意修改、删除；③开启篡改自动恢复——部署网页防篡改系统，发现内容被修改后，立即自动恢复为原始正常内容。",
   "chart": "| 防护措施 | 要点 |\n| --- | --- |\n| 文件哈希校验 | 为核心文件生成唯一校验值，定期检测是否被篡改、替换 |\n| 核心文件只读保护 | 核心页面、代码、配置等文件设为只读权限，禁止随意修改、删除 |\n| 开启篡改自动恢复 | 部署网页防篡改系统，发现内容被修改后立即自动恢复为原始正常内容 |",
   "traps": "网页篡改常借助上传webshell获得控制权限；防护三措施分别为哈希校验、只读保护、自动恢复，注意自动恢复依赖网页防篡改系统。",
   "evidence": "第17页\"代码与内容攻击--网页篡改\"：定义、常见场景与防护措施三框。"
  },
  {
   "kid": "kb-u-022-014",
   "title": "弱口令爆破与凭证填充的定义与防护",
   "pages": [
    18
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "弱口令爆破：穷举密码组合直到找到正确密码（如123456、qwer、生日、手机号后六位）。防护措施：①严格密码复杂度要求——密码需包含数字、字母、特殊符号，长度不低于8位，杜绝简单弱口令；②多因素认证——除密码外，增加短信验证码、邮箱验证、指纹、人脸等二次验证。凭证填充：攻击者用某平台泄露的账号、密码组合，批量尝试登录其他平台，利用用户\"一密多用\"的习惯盗取账号。防护措施：①异常IP登录限制——设置陌生IP、异地登录提醒与拦截，发现异常登录立即冻结账号；②设备绑定——绑定用户id与设备信息，当发现用户更换设备后，增加短信验证码、人脸等验证机制。",
   "chart": "| 攻击类型 | 定义 | 防护措施 |\n| --- | --- | --- |\n| 弱口令爆破 | 穷举密码组合直到找到正确密码（如123456、qwer、生日、手机号后六位） | 严格密码复杂度要求（含数字/字母/特殊符号、不低于8位）；多因素认证 |\n| 凭证填充 | 用某平台泄露的账号密码组合批量尝试登录其他平台，利用一密多用习惯盗取账号 | 异常IP登录限制（陌生IP/异地登录提醒拦截、异常登录立即冻结账号）；设备绑定 |",
   "traps": "凭证填充利用用户\"一密多用\"习惯，用已泄露凭据撞库；弱口令爆破是穷举密码组合；两者的防护措施分别对应密码复杂度/多因素认证与异常IP限制/设备绑定。",
   "evidence": "第18页\"身份与访问攻击\"：弱口令爆破与凭证填充定义及各自防护措施。"
  },
  {
   "kid": "kb-u-022-015",
   "title": "短信轰炸定义、场景与防护措施",
   "pages": [
    19
   ],
   "pcls": "concept_definition",
   "disp": "keep",
   "examability": "objective",
   "points": "短信轰炸是指网站、APP的短信发送接口未做安全校验，黑客通过工具反复调用该接口，向指定手机号码疯狂发送验证码、推广短信，导致用户手机被大量短信轰炸。常见场景：APP注册登录页面、找回密码页面的短信验证码，新开户、绑定手机号等场景。防护措施：①图形验证码——发短信前增加图形验证码，必须完成人机验证，杜绝工具自动调用接口；②限制发送频率——限制单个手机号、单个IP的短信发送次数，比如1分钟内最多发1条，1小时内不超过5条。",
   "chart": "| 防护措施 | 要点 |\n| --- | --- |\n| 图形验证码 | 发短信前增加图形验证码，必须完成人机验证，杜绝工具自动调用接口 |\n| 限制发送频率 | 限制单个手机号、单个IP的短信发送次数，如1分钟内最多1条、1小时内不超过5条 |",
   "traps": "短信轰炸的根本原因是短信发送接口未做安全校验；防护手段是人机验证（图形验证码）与发送频率限制双管齐下。",
   "evidence": "第19页\"短信轰炸\"：定义、常见场景与防护措施两框。"
  },
  {
   "kid": "kb-u-022-016",
   "title": "常见安全编码反例四大类",
   "pages": [
    21
   ],
   "pcls": "taxonomy_framework",
   "disp": "keep",
   "examability": "objective",
   "points": "常见安全编码反例分为四大类：①认证与授权——硬编码密码、弱加密、越权、会话管理；②文件操作——文件上传绕过、路径遍历；③信息泄露——明文传输、注释泄露、源码泄露、日志；④接口与逻辑——重定向跳转未校验。",
   "chart": "| 反例类别 | 包含的问题 |\n| --- | --- |\n| 认证与授权 | 硬编码密码、弱加密、越权、会话管理 |\n| 文件操作 | 文件上传绕过、路径遍历 |\n| 信息泄露 | 明文传输、注释泄露、源码泄露、日志 |\n| 接口与逻辑 | 重定向跳转未校验 |",
   "traps": "越权与会话管理属认证与授权类；文件上传绕过与路径遍历属文件操作类；重定向跳转未校验属接口与逻辑类；注释泄露属信息泄露类。",
   "evidence": "第21页\"常见安全编码反例\"：四大类框图及各类型包含的问题。"
  },
  {
   "kid": "kb-u-022-017",
   "title": "硬编码密码反例与修正原则",
   "pages": [
    22
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：开发人员在代码中直接将数据库密码、API密钥以字符串常量写入源代码，或在配置文件中明文存储。原理分析：①代码一旦发布，任何能获取到源代码或编译后字节码的人员（内部员工、外包人员、反编译攻击者）都可直接读取凭据；②Java等易反编译的语言，使用JD-GUI等工具即可还原代码逻辑；③所有环境（开发/测试/生产）使用同一套硬编码密码时，一旦泄露则全线失守。修正原则：①密码和密钥不应出现在代码中，应存放在独立的配置中心或密钥管理系统，程序运行时动态读取；②不同环境使用不同凭据，密钥定期轮换；③配置文件的密码加密存储。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 代码中直接写入数据库密码、API密钥字符串常量，或在配置文件中明文存储 |\n| 原理分析 | 源码/字节码可被直接读取；Java等易反编译可还原逻辑；全环境同一硬编码密码一旦泄露全线失守 |\n| 修正原则 | 密钥不写入代码，放独立配置中心或密钥管理系统运行时读取；不同环境不同凭据、定期轮换；配置文件密码加密存储 |",
   "traps": "硬编码密码的风险在于所有环境使用同一凭据会全线失守；修正关键是密钥管理系统/配置中心动态读取，而非仅在配置文件里换一种写法。",
   "evidence": "第22页\"认证与授权反例--硬编码密码\"：反例场景、原理分析三条与修正原则三条。"
  },
  {
   "kid": "kb-u-022-018",
   "title": "弱加密算法反例与修正原则",
   "pages": [
    23
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：使用MD5对用户密码进行哈希存储，或使用DES算法对敏感数据进行加密传输。原理分析：①DES密钥长度仅56位，以现代计算机算力暴力穷举可在数小时内破解；②MD5已被证实存在碰撞攻击，可构造两个不同输入产生相同MD5值，绕过密码校验；③不使用加盐（Salt）直接对密码哈希，彩虹表攻击可快速逆向还原原始密码。修正原则：①密码存储应使用BCrypt、scrypt、PBKDF2等专门设计的密码哈希算法，且自动加入随机盐值；②数据加密应使用AES-256（对称加密）或RSA-2048（非对称加密）以上强度的算法，或国密SM4、SM2算法；③哈希完整性校验应使用SHA-256及以上，或国密SM3算法。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 使用MD5对用户密码哈希存储，或使用DES对敏感数据加密传输 |\n| 原理分析 | DES密钥仅56位可暴力穷举；MD5存在碰撞攻击可绕过校验；不加盐哈希可被彩虹表逆向还原 |\n| 修正原则 | 密码存储用BCrypt/scrypt/PBKDF2并自动加随机盐；数据加密用AES-256或RSA-2048以上或国密SM4/SM2；完整性校验用SHA-256及以上或国密SM3 |",
   "traps": "密码哈希应用BCrypt/scrypt/PBKDF2并加盐，而非MD5/SHA；对称加密AES-256、非对称RSA-2048，国密对应SM4（对称）/SM2（非对称）；哈希完整性校验用SHA-256或SM3。",
   "evidence": "第23页\"认证与授权反例--弱加密算法\"：反例场景、原理分析三条与修正原则三条。"
  },
  {
   "kid": "kb-u-022-019",
   "title": "垂直越权反例与修正原则",
   "pages": [
    24
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：后台管理系统中，普通用户在前端看不到\"删除用户\"按钮（前端隐藏了），但攻击者直接访问以下URL，删除成功（如admin.com/user/delete?id=1）。原理分析：①垂直越权的本质是\"低权限用户做了高权限的事\"；②开发人员错误地认为\"前端隐藏了按钮，用户就操作不了\"，但攻击者可直接在地址栏输入URL或通过工具发送POST请求；③服务器未做角色校验，直接根据上送参数进行处理，执行删除操作。修正原则：每个敏感操作在后端必须进行角色权限校验，推荐RBAC（基于角色的访问控制）模型，在接口入口处统一校验当前用户角色是否包含操作权限。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 普通用户前端看不到删除用户按钮，但攻击者直接访问URL即可删除成功 |\n| 原理分析 | 本质是低权限用户做了高权限的事；前端隐藏按钮不可信，攻击者可直接发URL/POST请求；服务器未做角色校验 |\n| 修正原则 | 每个敏感操作后端必须角色权限校验，推荐RBAC模型，接口入口统一校验当前用户角色是否包含操作权限 |",
   "traps": "垂直越权是低权限用户做了高权限的事（跨角色）；防护关键是后端接口入口做角色权限校验（RBAC），不能依赖前端隐藏按钮。",
   "evidence": "第24页\"认证与授权反例--垂直越权\"：反例场景、原理分析三条与修正原则。"
  },
  {
   "kid": "kb-u-022-020",
   "title": "水平越权反例与修正原则",
   "pages": [
    25
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：用户登录后查看自己的订单，URL为https://shop.com/order/detail?orderId=1001，攻击者将orderId改为1002，即可查看到其他用户的订单信息。原理分析：①水平越权的本质是\"用户A做了用户B的事\"；②服务端从URL参数中或从上送请求报文获取资源ID，但没有校验该资源是否属于当前登录用户；③攻击者只需遍历ID即可访问或操作他人的数据。修正原则：用户身份应从服务端Session或Token中获取，而非从请求参数中读取；查询数据时必须将当前用户ID作为过滤条件之一，确保只能访问属于自己的数据。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 订单详情URL中orderId由1001改为1002即可查看他人订单 |\n| 原理分析 | 本质是用户A做了用户B的事；服务端从URL参数或请求报文获取资源ID但未校验归属；遍历ID即可访问他人数据 |\n| 修正原则 | 用户身份从服务端Session或Token获取，不从请求参数读取；查询数据时将当前用户ID作为过滤条件 |",
   "traps": "水平越权是用户A做了用户B的事（同级不同用户）；垂直越权是低权限做了高权限的事；水平越权防护要点是从服务端Session/Token取用户身份并以当前用户ID过滤数据。",
   "evidence": "第25页\"认证与授权反例--水平越权\"：反例场景、原理分析三条与修正原则。"
  },
  {
   "kid": "kb-u-022-021",
   "title": "会话管理不当反例与修正原则",
   "pages": [
    26
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：用户登录前后SessionID保持不变，登录后服务器未重新生成会话。原理分析：①攻击者事先准备好一个SessionID，通过某种方式（如邮件中的链接）诱使使用该SessionID登录，由于登录后SessionID未更新，攻击者拿着之前准备好的SessionID即可直接冒充该用户，无需知道用户名和密码；②即会话固定攻击。修正原则：①用户成功登录后立即重新生成SessionID，使攻击者预先准备的SessionID失效；②设置合理的会话超时时间，长时间无操作自动退出。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 用户登录前后SessionID保持不变，登录后服务器未重新生成会话 |\n| 原理分析 | 攻击者预先准备SessionID并诱导用户以其登录；登录后SessionID未更新，攻击者可用原SessionID冒充用户 |\n| 修正原则 | 用户成功登录后立即重新生成SessionID，使预置SessionID失效；设置合理会话超时时间，长时间无操作自动退出 |",
   "traps": "会话管理不当的核心是登录后未重新生成SessionID（会话固定攻击）；修正要点是登录成功后立即重新生成SessionID并设置会话超时。",
   "evidence": "第26页\"认证与授权反例--会话管理不当\"：反例场景、原理分析两条与修正原则两条。"
  },
  {
   "kid": "kb-u-022-022",
   "title": "文件上传绕过反例与修正原则",
   "pages": [
    27
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：网站允许用户上传头像文件，只在前端校验了文件后缀名为jpg或png，上传目录位于Web根目录下且具备可执行权限。原理分析：①攻击者可以构造一个包含WebShell的图片文件——文件后缀名为jpg或png，但文件内容中嵌入了PHP/JSP代码；②服务器只校验了后缀名而没有校验文件内容和MIME类型，文件上传后保存在Web可访问目录中；③攻击者直接在浏览器访问该文件的URL，服务器就会执行其中的脚本代码，攻击者可通过该脚本执行任意命令，进而完全控制服务器。修正原则：①文件后缀名使用白名单严格控制；②上传后校验文件头魔数（Magic Number）和MIME类型一致性；③上传目录设置为不可执行脚本；④文件存储路径使用随机数重命名，避免用户直接预测和访问。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 只在前端校验文件后缀名为jpg/png，上传目录位于Web根目录下且具备可执行权限 |\n| 原理分析 | 构造内容嵌有WebShell的图片文件；服务器只校验后缀名未校验内容与MIME；上传到Web可访问目录后访问URL即执行脚本，可完全控制服务器 |\n| 修正原则 | 后缀名白名单严格控制；校验文件头魔数（Magic Number）与MIME类型一致性；上传目录不可执行脚本；存储路径随机数重命名 |",
   "traps": "文件上传绕过利用了只校验后缀名的缺陷；修正需同时做后缀名白名单、文件头魔数与MIME校验、上传目录不可执行、随机重命名。",
   "evidence": "第27页\"文件操作反例--文件上传绕过\"：反例场景、原理分析三条与修正原则四条。"
  },
  {
   "kid": "kb-u-022-023",
   "title": "路径遍历反例与修正原则",
   "pages": [
    28
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：程序根据用户传入的文件名参数拼接路径读取文件内容。原理分析：①攻击者在fileName参数中传入\"../../etc/passwd\"，拼接后路径变为/data/../../etc/passwd，即穿越到系统敏感目录，从而读取服务器上的密码文件、配置文件等敏感信息；②在Windows系统上还可使用\"..\\..\\\"进行穿越。修正原则：①对用户输入的文件名进行严格过滤，禁止包含../、./、..\\等目录穿越字符；②不使用用户传入的文件名，而是使用随机ID映射到实际文件路径；③限制文件读取范围在指定的目录内，并校验最终路径是否在允许范围内。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 程序根据用户传入的文件名参数拼接路径读取文件内容 |\n| 原理分析 | 传入../../etc/passwd使拼接路径穿越到系统敏感目录，读取密码文件、配置文件；Windows可用..\\..\\穿越 |\n| 修正原则 | 过滤文件名中../、./、..\\等目录穿越字符；用随机ID映射实际文件路径；限制读取范围在指定目录并校验最终路径 |",
   "traps": "路径遍历利用../（Linux）和..\\（Windows）穿越目录；修正不能只做简单过滤，还需随机ID映射与最终路径范围校验。",
   "evidence": "第28页\"文件操作反例--路径遍历\"：反例场景、原理分析两条与修正原则三条。"
  },
  {
   "kid": "kb-u-022-024",
   "title": "明文传输敏感数据反例与修正原则",
   "pages": [
    29
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：网站登录页面使用HTTP协议，用户名和密码以明文在网络上传输；或者将身份证号、银行卡号放在URL的查询参数中传递。原理分析：①在公共WiFi、咖啡馆等网络环境下，攻击者可使用抓包工具（如Wireshark）轻松截获HTTP明文流量，直接获取用户的登录凭据；②URL参数还会被浏览器历史记录、代理服务器日志等记录，增大了泄露面。修正原则：①全站强制启用HTTPS，关闭http端口；②敏感信息（密码、身份证、银行卡号）必须使用POST请求体传输，且应用层额外加密；③密码输入使用安全密码键盘（随机乱序键盘），防止键盘记录器窃取密码；④避免在URL、日志中暴露敏感数据。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 登录页面用HTTP明文传输用户名密码；身份证号、银行卡号放URL查询参数传递 |\n| 原理分析 | 公共网络下可用Wireshark等截获HTTP明文流量；URL参数会被浏览器历史记录、代理服务器日志记录 |\n| 修正原则 | 全站强制HTTPS并关闭http端口；敏感信息用POST请求体且应用层额外加密；使用安全密码键盘；避免在URL、日志暴露敏感数据 |",
   "traps": "敏感信息应通过POST请求体传输而非URL查询参数；仅靠HTTPS不够，敏感信息还需应用层额外加密；密码输入可用随机乱序安全密码键盘防键盘记录器。",
   "evidence": "第29页\"信息泄露反例--明文传输敏感数据\"：反例场景、原理分析两条与修正原则四条。"
  },
  {
   "kid": "kb-u-022-025",
   "title": "程序注释与日志信息泄露反例与修正原则",
   "pages": [
    30
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "注释泄露反例场景：开发人员在HTML页面中遗留了包含TODO事项、数据库表结构、内网IP地址、接口调用方式等敏感信息的HTML注释。原理分析：①HTML注释会被浏览器完整渲染到网页源代码中，任何用户都可以通过\"查看网页源代码\"看到这些注释；②攻击者从注释中获取了数据库表名、内网IP等敏感信息后，可以更有针对性地构造攻击载荷。修正原则：①不要在HTML注释中遗留任何敏感技术信息；②使用工具扫描并清理代码中的所有敏感注释。日志泄露反例场景：将用户密码、身份证号、银行卡号、手机号等明文打印到日志文件中。原理分析：①日志文件通常被运维和开发人员访问，且长期保留；②一旦日志系统被攻破或内部人员泄露日志，将导致大规模用户敏感数据泄露。修正原则：①日志中严禁打印密码、完整身份证号、银行卡号等敏感信息；②必须记录时需进行脱敏处理，如\"密码：***\"\"身份证：110***********1234\"；③日志文件设置严格的访问权限控制，定期进行日志内容审计。",
   "chart": "| 类型 | 反例场景 | 原理分析 | 修正原则 |\n| --- | --- | --- | --- |\n| 注释泄露 | HTML页面遗留含TODO事项、数据库表结构、内网IP、接口调用方式的注释 | 注释被渲染到网页源码，任何用户可查看网页源代码获取；据此可针对性构造攻击载荷 | 不在HTML注释遗留敏感技术信息；用工具扫描清理敏感注释 |\n| 日志泄露 | 将密码、身份证号、银行卡号、手机号等明文打印到日志文件 | 日志通常被运维和开发人员访问且长期保留；被攻破或泄露将导致大规模敏感数据泄露 | 严禁打印密码/完整身份证/银行卡号；必须记录时脱敏处理；日志文件严格访问权限控制并定期审计 |",
   "traps": "HTML注释会被浏览器渲染到网页源代码中，属于可见泄露；日志脱敏示例为部分掩码；日志防护需权限控制与定期审计，而非仅关闭日志。",
   "evidence": "第30页\"信息泄露反例--程序注释、日志\"：注释与日志两栏各自的反例场景、原理分析与修正原则。"
  },
  {
   "kid": "kb-u-022-026",
   "title": "源码泄露与移动端未加固反例与修正原则",
   "pages": [
    31
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "源码泄露反例场景：开发人员将包含.svn或.git目录的代码文件夹直接复制到线上Web服务器部署（访问https://target.com/.git/config会返回仓库配置）。原理分析：①.git目录中存储了完整的版本历史记录和源代码文件副本；②攻击者可通过工具还原所有源代码。修正原则：线上部署仅发布必要的文件，删除.svn、.git等版本控制目录。移动端未做代码加固混淆：移动端App（APK/IPA）发布时直接使用未混淆的Release包，未对代码做任何保护处理。原理分析：①移动端执行码中包含接口地址、加密密钥、Token签名算法等关键信息；②APK文件本质上是一个ZIP压缩包，攻击者使用工具即可将APK反编译为Java代码，直接阅读接口调用逻辑，获取上述关键信息。修正原则：①客户端代码使用专用工具进行加固、混淆、压缩和优化，提高反编译和阅读难度；②关键密钥不应放在客户端代码中，应放在服务端；③接口通信使用签名校验、加解密和防重放机制。",
   "chart": "| 类型 | 反例场景 | 原理分析 | 修正原则 |\n| --- | --- | --- | --- |\n| 源码泄露 | 将含.svn/.git目录的代码文件夹直接复制到线上Web服务器部署 | .git目录存有完整版本历史记录和源代码副本，攻击者可用工具还原全部源码 | 线上部署仅发布必要文件，删除.svn、.git等版本控制目录 |\n| 移动端未加固混淆 | 发布时直接使用未混淆的Release包，未做代码保护 | 执行码含接口地址、加密密钥、Token签名算法等关键信息；APK本质是ZIP包，可被反编译为Java代码 | 客户端加固、混淆、压缩和优化；关键密钥放服务端不放客户端；接口通信做签名校验、加解密和防重放 |",
   "traps": "源码泄露源于误部署.svn/.git版本控制目录；移动端加固不只是混淆，还需密钥不放客户端、接口签名校验/加解密/防重放。",
   "evidence": "第31页\"信息泄露反例--源码、执行码\"：源码泄露与移动端未做代码加固混淆两块的反例场景、原理分析与修正原则。"
  },
  {
   "kid": "kb-u-022-027",
   "title": "重定向未校验反例与修正原则",
   "pages": [
    32
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "反例场景：用户登录成功后，程序将页面重定向到URL参数中指定的地址，但未验证目标域名是否合法。原理分析：①攻击者构造恶意链接https://bank.com/login?redirect=https://evil.com，用户在bank.com登录后，浏览器自动跳转到攻击者控制的evil.com网站；②如果evil.com伪造了与bank.com一模一样的登录页面，用户可能会再次输入密码，导致钓鱼攻击成功。修正原则：①限制所有重定向的目标URL必须属于白名单中的可信域名；②尽量避免使用用户传入的URL作为重定向目标，改用服务端固定的映射关系；③对外部链接跳转增加中间确认页面，告知用户即将离开当前站点。",
   "chart": "| 项目 | 要点 |\n| --- | --- |\n| 反例场景 | 登录成功后将页面重定向到URL参数指定地址，未验证目标域名是否合法 |\n| 原理分析 | 构造redirect=https://evil.com链接，用户在bank.com登录后自动跳转到evil.com；若伪造相同登录页可能诱导再次输入密码，钓鱼成功 |\n| 修正原则 | 重定向目标URL必须在白名单可信域名内；尽量不用用户传入URL，改用服务端固定映射；外部跳转增加中间确认页面 |",
   "traps": "重定向未校验可被用于钓鱼；修正首选白名单域名校验或服务端固定映射，并可加中间确认页；不能仅检查URL是否以http开头。",
   "evidence": "第32页\"接口与逻辑反例--重定向未校验\"：反例场景、原理分析两条与修正原则三条。"
  },
  {
   "kid": "kb-u-022-028",
   "title": "总行安全开发四类防护能力",
   "pages": [
    34
   ],
   "pcls": "taxonomy_framework",
   "disp": "keep",
   "examability": "objective",
   "points": "总行安全开发能力分为四类：①客户端安全防护能力——移动应用安全监测；②输入安全防护能力——密码键盘、自定义键盘；③通讯安全防护能力——防篡改、防泄露；④源码安全防护能力——源码安全扫描、应用安全加固。",
   "chart": "| 防护能力 | 对应能力项 |\n| --- | --- |\n| 客户端安全防护能力 | 移动应用安全监测 |\n| 输入安全防护能力 | 密码键盘、自定义键盘 |\n| 通讯安全防护能力 | 防篡改、防泄露 |\n| 源码安全防护能力 | 源码安全扫描、应用安全加固 |",
   "traps": "密码键盘、自定义键盘属于输入安全防护能力而非客户端安全；移动应用安全监测属客户端安全防护；源码安全扫描与应用安全加固属源码安全防护。",
   "evidence": "第34页\"总行安全开发能力介绍\"：四类防护能力框图及对应能力项。"
  },
  {
   "kid": "kb-u-022-029",
   "title": "移动应用安全监测平台防护原理",
   "pages": [
    35
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "移动应用安全监测平台通过在APP中植入探针，能够持续监测设备上的高危行为（如拟人化点击、屏幕共享、仿冒应用、远程控制、设备信息篡改等），提供攻击监测、预警、阻断、溯源全流程安全能力。防护原理四环节：①客户端探针——实时采集应用运行过程中的设备、系统、应用、行为四个维度的数据；②服务端分析——事前定制各类安全控制策略，利用大数据分析与规则引擎，实时分析应用遇到的运行时攻击，支持定位溯源攻击设备、攻击方式、攻击手段；③前端拦截——根据后端下发的风险事件和安全控制策略，进行前端拦截，如弹窗提示、强制退出等；④风控预警——可将风险事件发送至风控系统或交易系统做命中风控。适用场景：国内手机银行、海外手机银行等移动端APP。",
   "chart": "| 环节 | 要点 |\n| --- | --- |\n| 客户端探针 | 实时采集应用运行过程中的设备、系统、应用、行为四个维度数据 |\n| 服务端分析 | 事前定制安全控制策略，利用大数据分析与规则引擎实时分析运行时攻击，支持定位溯源攻击设备/方式/手段 |\n| 前端拦截 | 根据后端下发的风险事件和安全控制策略进行前端拦截，如弹窗提示、强制退出 |\n| 风控预警 | 将风险事件发送至风控系统或交易系统做命中风控 |",
   "traps": "客户端探针采集设备、系统、应用、行为四个维度数据；服务端负责分析溯源；前端拦截手段如弹窗提示、强制退出；风控预警对接风控/交易系统。",
   "evidence": "第35页\"客户端安全--移动应用安全监测平台\"：平台能力描述、防护原理四环节与适用场景。"
  },
  {
   "kid": "kb-u-022-030",
   "title": "密码输入安全控件防护原理",
   "pages": [
    36
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "密码输入安全控件使用密码控件实现用户输入密码、短信验证码等敏感信息的实时加密，\"一次一密\"，可有效防范重放攻击。简要流程：加密时先对称加密、后非对称加密；解密时先非对称解密、再对称解密。会话密钥协商：客户端随机数Rc与客户端随机数Rs（原文标注为\"服务端随机数Rs\"）合成对称密钥R；客户端用公钥Pc非对称加密客户端随机数得到密文Erc，连同业务密文E一并发送服务端；服务端用私钥Ps解密得到客户端随机数Rc，与随机数Rs合成对称密钥R，再用对称密钥R解密业务密文E得到明文M。适用场景：登录密码、支付密码、短信验证码、修改密码、手势密码等场景。",
   "chart": "| 环节 | 要点 |\n| --- | --- |\n| 核心思想 | 对密码、短信验证码等敏感信息实时加密，一次一密，防范重放攻击 |\n| 加解密顺序 | 加密：先对称加密后非对称加密；解密：先非对称解密再对称解密 |\n| 密钥交换 | 客户端随机数Rc与服务端随机数Rs合成对称密钥R；公钥Pc加密随机数形成密文Erc送服务端；服务端私钥Ps解密恢复Rc并合成R，解密业务密文E |\n| 适用场景 | 登录密码、支付密码、短信验证码、修改密码、手势密码等 |",
   "traps": "加密顺序是先对称后非对称，解密顺序是先非对称后对称（顺序相反）；\"一次一密\"主要防范重放攻击；会话密钥由双方随机数合成，公钥/私钥用于传递随机数。",
   "evidence": "第36页\"输入安全--密码输入安全控件\"：能力描述、防护原理简要流程与详细流程拆解、适用场景。"
  },
  {
   "kid": "kb-u-022-031",
   "title": "自定义键盘防护原理",
   "pages": [
    37
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "自定义键盘针对数字、金额、车牌、银行卡号、身份证等多种业务场景，定制对应输入键盘。防护原理四项：①系统输入法会记忆输入内容、云端同步词库——银行卡号、身份证、手机号、大额金额属于强敏感数据，极易被输入法本地日志、云端同步、用户词库留存；②可防御键盘记录器——系统键盘走系统标准输入事件，全局键盘钩子、录屏木马、远控工具可轻易捕获每一次按键；③防输入法劫持——恶意App可劫持系统默认输入法，替换成钓鱼键盘盗号；自定义键盘完全由当前App自研渲染，无法被外部劫持替换；④防止剪贴板窃取——敏感数字常出现\"复制粘贴\"操作，系统键盘配合系统剪贴板，恶意App、网页脚本可后台轮询读取剪贴板，盗走卡号、身份证等敏感信息。",
   "chart": "| 防护原理 | 要点 |\n| --- | --- |\n| 规避输入法记忆与云端同步 | 输入法会记忆输入内容、云同步词库，敏感数据易被本地日志、云同步、用户词库留存 |\n| 防键盘记录器 | 系统键盘走系统标准输入事件，易被全局键盘钩子、录屏木马、远控工具捕获；自定义键盘可规避 |\n| 防输入法劫持 | 恶意App可劫持系统默认输入法替换为钓鱼键盘；自定义键盘由当前App自研渲染，无法被外部劫持替换 |\n| 防剪贴板窃取 | 系统键盘配合系统剪贴板易被恶意App、网页脚本后台轮询读取；避免敏感信息经剪贴板泄露 |",
   "traps": "自定义键盘由当前App自研渲染，不能被外部劫持替换；系统键盘走系统标准输入事件，易被全局键盘钩子、录屏木马、远控工具捕获。",
   "evidence": "第37页\"输入安全--自定义键盘\"：能力描述与防护原理四条、适用场景。"
  },
  {
   "kid": "kb-u-022-032",
   "title": "通讯安全防篡改、防泄露防护原理",
   "pages": [
    38
   ],
   "pcls": "mechanism_process",
   "disp": "keep",
   "examability": "objective",
   "points": "通讯安全基于国密算法对传输报文进行加密、验签，实现防泄露、防篡改保护。防护原理五项：①全链路密文——SM4加密业务报文，SM2封装会话密钥，网络抓包无法窃取明文；②防篡改——SM3哈希校验，报文任何修改均可即时识别；③身份可信——SM2签名防伪造、防抵赖、防中间人攻击；④密钥安全——临时会话密钥单次有效，核心秘钥不暴露，降低密钥泄露影响面；⑤自主可控——使用行内统一的国密算法，规避境外算法后门与供应链风险。",
   "chart": "| 防护原理 | 要点 |\n| --- | --- |\n| 全链路密文 | SM4加密业务报文，SM2封装会话密钥，网络抓包无法窃取明文 |\n| 防篡改 | SM3哈希校验，报文任何修改均可即时识别 |\n| 身份可信 | SM2签名防伪造、防抵赖、防中间人攻击 |\n| 密钥安全 | 临时会话密钥单次有效，核心秘钥不暴露 |\n| 自主可控 | 使用行内统一国密算法，规避境外算法后门与供应链风险 |",
   "traps": "国密算法分工：SM4用于加密业务报文（对称），SM2用于封装会话密钥与签名（非对称），SM3用于哈希校验防篡改；切勿混淆SM2与SM3用途。",
   "evidence": "第38页\"通讯安全--防篡改、防泄露\"：能力描述与防护原理五条。"
  },
  {
   "kid": "kb-u-022-033",
   "title": "源码安全扫描与应用安全加固",
   "pages": [
    39
   ],
   "pcls": "mixed",
   "disp": "keep",
   "examability": "objective",
   "points": "源码安全扫描：基于代码安全检测系统，可对Java、C/C++、Objective-C、Java(Android)、HTML、JavaScript等语言进行源码安全扫描，发现源码中的安全问题。应用安全加固：基于移动应用加固系统，可对移动应用进行加固，实现对逆向分析、二次打包、调试及注入、应用数据窃取等攻击手段的有效防护。",
   "chart": "| 能力 | 要点 |\n| --- | --- |\n| 源码安全扫描 | 对Java、C/C++、Objective-C、Java(Android)、HTML、JavaScript等语言进行源码安全扫描 |\n| 应用安全加固 | 对移动应用进行加固，有效防护逆向分析、二次打包、调试及注入、应用数据窃取等攻击 |",
   "traps": "源码安全扫描覆盖多种开发语言；应用安全加固主要防护移动端面临的逆向分析、二次打包、调试与注入、应用数据窃取；扫描工具界面截图属操作/界面，不作知识点。",
   "evidence": "第39页\"源码安全--源代码安全扫描、应用加固\"：两项能力文字说明（下半页工具界面截图不抽取）。"
  }
 ],
 "q": [
  {
   "qid": "q-u-022-001",
   "qtype": "single",
   "stem": "下列不属于WEB应用攻击的是（）。",
   "options": [
    "A. SQL注入",
    "B. XSS跨站脚本",
    "C. CSRF跨站请求伪造",
    "D. DDoS分布式拒绝服务攻击"
   ],
   "answer": "D",
   "explanation": "第4页攻击类型分类：WEB应用攻击包括SQL注入、XSS跨站、CSRF；DDoS分布式拒绝服务属于网络层攻击。",
   "kb": "kb-u-022-001",
   "pages": [
    4
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-002",
   "qtype": "multi",
   "stem": "下列属于网络层攻击的有（）。",
   "options": [
    "A. DDoS分布式拒绝服务攻击",
    "B. MITM中间人攻击",
    "C. SQL注入",
    "D. 弱口令爆破"
   ],
   "answer": [
    "A",
    "B"
   ],
   "explanation": "第4页攻击类型分类：网络层攻击包括DDoS分布式拒绝服务、MITM中间人；SQL注入属WEB应用攻击，弱口令爆破属身份与访问攻击。",
   "kb": "kb-u-022-001",
   "pages": [
    4
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-003",
   "qtype": "single",
   "stem": "下列不属于SQL注入攻击本质三要素的是（）。",
   "options": [
    "A. 用户可控输入",
    "B. 字符串拼接SQL",
    "C. 缺乏输入验证",
    "D. 浏览器自动携带Cookie"
   ],
   "answer": "D",
   "explanation": "第5页SQL注入本质：用户可控输入 + 字符串拼接SQL + 缺乏输入验证；浏览器携带Cookie是CSRF的利用条件而非SQL注入本质。",
   "kb": "kb-u-022-002",
   "pages": [
    5
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-004",
   "qtype": "judge",
   "stem": "SQL注入是一类通过向应用程序输入端注入恶意SQL指令，使服务器在执行查询时被迫执行攻击者构造的SQL语句的攻击方式。",
   "options": [
    "正确",
    "错误"
   ],
   "answer": "正确",
   "explanation": "第5页SQL注入定义原文：SQL注入是一类通过向应用程序输入端注入恶意SQL指令，使服务器在执行查询时被迫执行攻击者构造的SQL语句的攻击方式。",
   "kb": "kb-u-022-002",
   "pages": [
    5
   ],
   "difficulty": 1,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-005",
   "qtype": "multi",
   "stem": "下列属于SQL注入防护措施的有（）。",
   "options": [
    "A. 采用预编译语句",
    "B. 输入过滤与转义",
    "C. 部署Web应用防火墙",
    "D. 遵循最小权限原则",
    "E. 将用户输入直接拼接进SQL语句模板"
   ],
   "answer": [
    "A",
    "B",
    "C",
    "D"
   ],
   "explanation": "第7页SQL注入防护四项措施：采用预编译语句、输入过滤与转义、部署Web应用防火墙、遵循最小权限原则；E正是漏洞成因。",
   "kb": "kb-u-022-003",
   "pages": [
    7
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-006",
   "qtype": "single",
   "stem": "Java中使用prepareStatement进行SQL注入防护，体现的核心措施是（）。",
   "options": [
    "A. 采用预编译语句，将SQL语句的结构与数据分离",
    "B. 部署Web应用防火墙",
    "C. 遵循最小权限原则",
    "D. 开启Cookie的HttpOnly"
   ],
   "answer": "A",
   "explanation": "第7页：采用预编译语句是将SQL语句的“结构”和“数据”分离，先定义SQL语句模板，再将用户输入作为“参数”传入，如Java的prepareStatement。",
   "kb": "kb-u-022-003",
   "pages": [
    7
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-007",
   "qtype": "judge",
   "stem": "XSS攻击注入的恶意脚本是在被注入页面的服务器端执行的。",
   "options": [
    "正确",
    "错误"
   ],
   "answer": "错误",
   "explanation": "第8页：XSS是攻击者向网页注入恶意脚本，当受害者打开被注入的页面时，这些脚本在受害者的浏览器（客户端）执行，而非服务器端执行。",
   "kb": "kb-u-022-004",
   "pages": [
    8
   ],
   "difficulty": 1,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-008",
   "qtype": "single",
   "stem": "XSS攻击流程中，用户在浏览器执行恶意脚本后被窃取的数据最终被发送到（）。",
   "options": [
    "A. 攻击者的服务器",
    "B. 网站服务器数据库",
    "C. 受害者浏览器缓存",
    "D. Web应用防火墙"
   ],
   "answer": "A",
   "explanation": "第8页攻击流程图：攻击者发送恶意代码→网站服务器存入数据库→用户访问页面→浏览器渲染并执行js脚本→用户数据被窃取至攻击者的服务器。",
   "kb": "kb-u-022-004",
   "pages": [
    8
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-009",
   "qtype": "single",
   "stem": "为防止JavaScript读取Cookie，XSS防护中应设置（）。",
   "options": [
    "A. Cookie的HttpOnly=true",
    "B. 启用CSP",
    "C. 输出内容进行HTML实体编码",
    "D. 校验HTTP Referer"
   ],
   "answer": "A",
   "explanation": "第9页XSS防护：Cookie保护措施为设置Cookie的HttpOnly=true，禁止JavaScript读取Cookie。",
   "kb": "kb-u-022-005",
   "pages": [
    9
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-010",
   "qtype": "multi",
   "stem": "下列属于XSS攻击防护措施的有（）。",
   "options": [
    "A. 输入内容过滤，设置黑白名单过滤危险字符",
    "B. 输出内容进行HTML实体编码",
    "C. 设置Cookie的HttpOnly=true",
    "D. 启用内容安全策略（CSP）",
    "E. 关闭HTTPS并使用明文传输"
   ],
   "answer": [
    "A",
    "B",
    "C",
    "D"
   ],
   "explanation": "第9页XSS防护五项措施：输入内容过滤、输出内容编码、Cookie保护（HttpOnly=true）、使用成熟安全开发框架、启用CSP；E与防护原则相悖。",
   "kb": "kb-u-022-005",
   "pages": [
    9
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-011",
   "qtype": "multi",
   "stem": "CSRF跨站请求伪造攻击的三个必要条件包括（）。",
   "options": [
    "A. 漏洞存在",
    "B. 用户已登录",
    "C. 诱导触发",
    "D. 目标网站存在SQL注入漏洞",
    "E. 受害者浏览器禁用Cookie"
   ],
   "answer": [
    "A",
    "B",
    "C"
   ],
   "explanation": "第10页CSRF攻击三个必要条件：漏洞存在（目标网站有可被预测和伪造的敏感操作请求）、用户已登录（浏览器中存有Cookie）、诱导触发（访问攻击者构造的恶意页面或链接）。",
   "kb": "kb-u-022-006",
   "pages": [
    10
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-012",
   "qtype": "judge",
   "stem": "CSRF是指攻击者诱导受害者进入第三方网站，在受害者不知情的情况下，以受害者的身份向目标网站发送恶意请求。",
   "options": [
    "正确",
    "错误"
   ],
   "answer": "正确",
   "explanation": "第10页CSRF定义原文：CSRF是指攻击者诱导受害者进入第三方网站，在受害者不知情的情况下，以受害者的身份向目标网站发送恶意请求。",
   "kb": "kb-u-022-006",
   "pages": [
    10
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-013",
   "qtype": "single",
   "stem": "CSRF防护中“验证交易来源”主要依据的是（）。",
   "options": [
    "A. HTTP Referer",
    "B. Cookie的HttpOnly属性",
    "C. CSP策略",
    "D. SM3哈希校验"
   ],
   "answer": "A",
   "explanation": "第11页CSRF防护：浏览器发起请求时会自动带上网站来源，验证HTTP Referer，只接收特定来源的请求。",
   "kb": "kb-u-022-007",
   "pages": [
    11
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-014",
   "qtype": "multi",
   "stem": "下列属于CSRF攻击防护措施的有（）。",
   "options": [
    "A. 在关键交易中添加短信验证码",
    "B. 在请求交易中包含随机数",
    "C. 验证交易来源（HTTP Referer）",
    "D. 对输出内容进行HTML实体编码",
    "E. 使用CDN网络提升抗压能力"
   ],
   "answer": [
    "A",
    "B",
    "C"
   ],
   "explanation": "第11页CSRF防护三项措施：添加验证码、交易中包含随机数、验证交易来源；D为XSS防护措施，E为DDoS防护措施。",
   "kb": "kb-u-022-007",
   "pages": [
    11
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-015",
   "qtype": "single",
   "stem": "DDoS攻击的三大类型中，最常见的是（）。",
   "options": [
    "A. 应用程序层攻击",
    "B. 网络层攻击",
    "C. 混合攻击",
    "D. 身份与访问攻击"
   ],
   "answer": "B",
   "explanation": "第12页DDoS三大类型：网络层攻击耗尽目标网络带宽与连接数，是最常见的DDoS类型；应用层攻击难以区分恶意与合法流量；混合攻击同时发起多种攻击、防御难度更高。",
   "kb": "kb-u-022-008",
   "pages": [
    12
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-016",
   "qtype": "multi",
   "stem": "DDoS分布式拒绝服务攻击的类型包括（）。",
   "options": [
    "A. 应用程序层攻击",
    "B. 网络层攻击",
    "C. 混合攻击",
    "D. 代码注入攻击"
   ],
   "answer": [
    "A",
    "B",
    "C"
   ],
   "explanation": "第12页DDoS攻击三大类型：应用程序层攻击（攻击HTTP服务层）、网络层攻击（耗尽带宽与连接数）、混合攻击（同时发起多种攻击）。",
   "kb": "kb-u-022-008",
   "pages": [
    12
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-017",
   "qtype": "single",
   "stem": "DDoS防护中，通过滑块验证码、JS浏览器校验、Cookie校验来区分机器人攻击与正常用户访问的措施是（）。",
   "options": [
    "A. 使用CDN网络",
    "B. 部署防火墙",
    "C. 人机验证",
    "D. 遵循最小权限原则"
   ],
   "answer": "C",
   "explanation": "第13页DDoS防护：人机验证通过滑块验证码、JS浏览器校验、Cookie校验等方式区分机器人攻击与正常用户访问，拦截自动化攻击请求。",
   "kb": "kb-u-022-009",
   "pages": [
    13
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-018",
   "qtype": "single",
   "stem": "伪造DNS响应包，将合法域名解析到恶意IP地址的中间人攻击类型是（）。",
   "options": [
    "A. WiFi仿冒",
    "B. DNS欺骗",
    "C. SSL劫持",
    "D. 凭证填充"
   ],
   "answer": "B",
   "explanation": "第14页MITM常见类型：DNS欺骗为伪造DNS响应包，将合法域名解析到恶意IP地址；WiFi仿冒是创建同名虚假热点；SSL劫持是伪造服务器证书解密HTTPS流量。",
   "kb": "kb-u-022-010",
   "pages": [
    14
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-019",
   "qtype": "multi",
   "stem": "MITM中间人攻击的防护措施包括（）。",
   "options": [
    "A. HTTPS证书校验",
    "B. 应用程序自身对敏感数据额外加密",
    "C. 仅依赖HTTPS而不做其他防护",
    "D. 在前端代码中校验服务端证书合法性"
   ],
   "answer": [
    "A",
    "B",
    "D"
   ],
   "explanation": "第14页MITM防护措施：HTTPS证书校验（使用HTTPS且强制校验证书，在前端代码中校验服务端证书合法性）与敏感数据加密（应用自身额外加密，避免依赖HTTPS的单一防护）；C与原文相反。",
   "kb": "kb-u-022-010",
   "pages": [
    14
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-020",
   "qtype": "multi",
   "stem": "网络爬虫的防护措施包括（）。",
   "options": [
    "A. 网络层限流，监测异常流量后封禁IP",
    "B. 应用层报文防护，实现报文加密、防篡改、防重放",
    "C. 关键交易增加验证码、短信、滑块等人机交互",
    "D. 仅将数据库账号设为只读即可",
    "E. 开放所有接口供外部访问"
   ],
   "answer": [
    "A",
    "B",
    "C"
   ],
   "explanation": "第15页网络爬虫防护三项措施：网络层限流（针对高频访问，监测异常流量后封禁IP）、应用层报文防护（加密、防篡改、防重放，使交易无法伪造）、增加人机交互。",
   "kb": "kb-u-022-011",
   "pages": [
    15
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-021",
   "qtype": "single",
   "stem": "逆向工程中，使用反编译工具将执行码转换为可读代码，静态分析其结构和逻辑，属于（）。",
   "options": [
    "A. 静态分析",
    "B. 动态分析",
    "C. 代码混淆",
    "D. 代码加固"
   ],
   "answer": "A",
   "explanation": "第16页：静态分析是使用反编译工具将执行码转换为可读代码并静态分析其结构和逻辑；动态分析是在调试环境中执行目标程序并监控其运行时行为。",
   "kb": "kb-u-022-012",
   "pages": [
    16
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-022",
   "qtype": "multi",
   "stem": "逆向工程的防护措施包括（）。",
   "options": [
    "A. 代码加固，给代码加防护锁，禁止调试篡改、防破解",
    "B. 代码混淆，把代码改名、打乱排版",
    "C. 将全部源码开源",
    "D. 关闭全部日志"
   ],
   "answer": [
    "A",
    "B"
   ],
   "explanation": "第16页逆向工程防护措施：代码加固（给代码加防护锁，禁止调试篡改、防破解、防乱用）与代码混淆（把代码改名、打乱排版，让人看不懂源码逻辑）。",
   "kb": "kb-u-022-012",
   "pages": [
    16
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-023",
   "qtype": "single",
   "stem": "网页篡改防护中，“为核心文件生成唯一校验值，定期检测文件是否被篡改、替换”对应的措施是（）。",
   "options": [
    "A. 文件哈希校验",
    "B. 核心文件只读保护",
    "C. 开启篡改自动恢复",
    "D. 文件后缀白名单控制"
   ],
   "answer": "A",
   "explanation": "第17页网页篡改防护：文件哈希校验即为核心文件生成唯一校验值，定期检测文件是否被篡改、替换；另两项为只读保护与部署防篡改系统自动恢复。",
   "kb": "kb-u-022-013",
   "pages": [
    17
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-024",
   "qtype": "single",
   "stem": "攻击者利用某平台泄露的账号、密码组合，批量尝试登录其他平台，属于（）。",
   "options": [
    "A. 弱口令爆破",
    "B. 凭证填充",
    "C. 短信轰炸",
    "D. 会话固定"
   ],
   "answer": "B",
   "explanation": "第18页：凭证填充是攻击者用某平台泄露的账号、密码组合，批量尝试登录其他平台，利用用户“一密多用”的习惯盗取账号。",
   "kb": "kb-u-022-014",
   "pages": [
    18
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-025",
   "qtype": "multi",
   "stem": "弱口令爆破的防护措施包括（）。",
   "options": [
    "A. 严格密码复杂度要求，密码含数字、字母、特殊符号且长度不低于8位",
    "B. 多因素认证，增加短信验证码、邮箱验证、指纹、人脸等二次验证",
    "C. 允许用户使用123456等简单口令",
    "D. 取消密码校验"
   ],
   "answer": [
    "A",
    "B"
   ],
   "explanation": "第18页弱口令爆破防护措施：严格密码复杂度要求（含数字、字母、特殊符号，长度不低于8位，杜绝简单弱口令）与多因素认证（短信验证码、邮箱验证、指纹、人脸等二次验证）。",
   "kb": "kb-u-022-014",
   "pages": [
    18
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-026",
   "qtype": "multi",
   "stem": "短信轰炸的防护措施包括（）。",
   "options": [
    "A. 发短信前增加图形验证码，完成人机验证",
    "B. 限制单个手机号、单个IP的短信发送次数",
    "C. 彻底关闭短信接口",
    "D. 取消短信内容校验"
   ],
   "answer": [
    "A",
    "B"
   ],
   "explanation": "第19页短信轰炸防护措施：图形验证码（必须完成人机验证，杜绝工具自动调用接口）与限制发送频率（限制单个手机号、单个IP的发送次数，如1分钟内最多1条、1小时内不超过5条）。",
   "kb": "kb-u-022-015",
   "pages": [
    19
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-027",
   "qtype": "single",
   "stem": "下列属于“信息泄露”类安全编码反例的是（）。",
   "options": [
    "A. 硬编码密码",
    "B. 路径遍历",
    "C. 注释泄露",
    "D. 重定向跳转未校验"
   ],
   "answer": "C",
   "explanation": "第21页常见安全编码反例分类：信息泄露类包含明文传输、注释泄露、源码泄露、日志；硬编码密码属认证与授权类，路径遍历属文件操作类，重定向跳转未校验属接口与逻辑类。",
   "kb": "kb-u-022-016",
   "pages": [
    21
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-028",
   "qtype": "single",
   "stem": "关于硬编码密码的修正原则，正确的是（）。",
   "options": [
    "A. 密码和密钥不应出现在代码中，应存放在独立的配置中心或密钥管理系统，程序运行时动态读取",
    "B. 所有环境共用同一套硬编码密码",
    "C. 配置文件中的密码明文存储即可",
    "D. 密钥长期不轮换更安全"
   ],
   "answer": "A",
   "explanation": "第22页硬编码密码修正原则：密码和密钥不应出现在代码中，应存放在独立的配置中心或密钥管理系统、程序运行时动态读取；不同环境使用不同凭据、密钥定期轮换；配置文件的密码加密存储。",
   "kb": "kb-u-022-017",
   "pages": [
    22
   ],
   "difficulty": 1,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-029",
   "qtype": "single",
   "stem": "按照弱加密算法反例的修正原则，用户密码存储应使用（）。",
   "options": [
    "A. MD5直接哈希",
    "B. DES加密",
    "C. BCrypt等专门设计的密码哈希算法并自动加入随机盐值",
    "D. 明文存储"
   ],
   "answer": "C",
   "explanation": "第23页修正原则：密码存储应使用BCrypt、scrypt、PBKDF2等专门设计的密码哈希算法，且自动加入随机盐值；MD5存在碰撞攻击、DES密钥仅56位可被暴力穷举。",
   "kb": "kb-u-022-018",
   "pages": [
    23
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-030",
   "qtype": "multi",
   "stem": "关于加密与哈希算法的选择，符合修正原则的有（）。",
   "options": [
    "A. 密码存储使用BCrypt、scrypt、PBKDF2并自动加入随机盐值",
    "B. 数据加密使用AES-256或RSA-2048以上强度算法",
    "C. 哈希完整性校验使用SHA-256及以上或国密SM3",
    "D. 对称加密使用DES",
    "E. 密码直接MD5哈希且不加盐"
   ],
   "answer": [
    "A",
    "B",
    "C"
   ],
   "explanation": "第23页修正原则：密码存储使用BCrypt/scrypt/PBKDF2并自动加随机盐；数据加密使用AES-256（对称）或RSA-2048（非对称）以上强度算法，或国密SM4、SM2；哈希完整性校验使用SHA-256及以上或国密SM3；DES密钥仅56位、MD5有碰撞攻击、不加盐易被彩虹表攻击。",
   "kb": "kb-u-022-018",
   "pages": [
    23
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-031",
   "qtype": "single",
   "stem": "垂直越权的本质是（）。",
   "options": [
    "A. 用户A做了用户B的事",
    "B. 低权限用户做了高权限的事",
    "C. 攻击者劫持了通信会话",
    "D. 服务器被上传了webshell"
   ],
   "answer": "B",
   "explanation": "第24页：垂直越权的本质是“低权限用户做了高权限的事”；水平越权的本质是“用户A做了用户B的事”。",
   "kb": "kb-u-022-019",
   "pages": [
    24
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-032",
   "qtype": "single",
   "stem": "水平越权修正原则中，用户身份应如何获取（）。",
   "options": [
    "A. 从URL参数中读取",
    "B. 从服务端Session或Token中获取",
    "C. 从请求体隐藏字段中读取",
    "D. 由前端传入userId参数"
   ],
   "answer": "B",
   "explanation": "第25页水平越权修正原则：用户身份应从服务端Session或Token中获取，而非从请求参数中读取；查询数据时须将当前用户ID作为过滤条件之一。",
   "kb": "kb-u-022-020",
   "pages": [
    25
   ],
   "difficulty": 1,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-033",
   "qtype": "single",
   "stem": "用户登录成功后立即重新生成SessionID，主要是为了防止（）。",
   "options": [
    "A. 会话固定攻击",
    "B. SQL注入攻击",
    "C. XSS跨站脚本攻击",
    "D. 短信轰炸"
   ],
   "answer": "A",
   "explanation": "第26页会话管理不当：攻击者预先准备SessionID并诱导用户以其登录，登录后SessionID未更新则攻击者可用该SessionID冒充用户；修正原则为用户成功登录后立即重新生成SessionID，使预先准备的SessionID失效。",
   "kb": "kb-u-022-021",
   "pages": [
    26
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-034",
   "qtype": "multi",
   "stem": "文件上传绕过的防护措施包括（）。",
   "options": [
    "A. 文件后缀名使用白名单严格控制",
    "B. 校验文件头魔数（Magic Number）和MIME类型一致性",
    "C. 上传目录设置为不可执行脚本",
    "D. 文件存储路径使用随机数重命名",
    "E. 仅在前端校验文件后缀名"
   ],
   "answer": [
    "A",
    "B",
    "C",
    "D"
   ],
   "explanation": "第27页文件上传绕过修正原则：后缀名使用白名单严格控制；上传后校验文件头魔数和MIME类型一致性；上传目录设置为不可执行脚本；文件存储路径使用随机数重命名。仅前端校验后缀名正是反例场景。",
   "kb": "kb-u-022-022",
   "pages": [
    27
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-035",
   "qtype": "single",
   "stem": "路径遍历攻击中，攻击者常向文件名参数传入的字符串是（）。",
   "options": [
    "A. ../../etc/passwd",
    "B. ' or 1=1 --",
    "C. <script>alert(1)</script>",
    "D. union select"
   ],
   "answer": "A",
   "explanation": "第28页路径遍历：攻击者在fileName参数中传入“../../etc/passwd”，拼接后路径穿越到系统敏感目录，读取密码文件、配置文件等敏感信息。",
   "kb": "kb-u-022-023",
   "pages": [
    28
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-036",
   "qtype": "multi",
   "stem": "路径遍历的修正原则包括（）。",
   "options": [
    "A. 对用户输入的文件名严格过滤，禁止包含../、./、..\\等目录穿越字符",
    "B. 不使用用户传入的文件名，而是使用随机ID映射到实际文件路径",
    "C. 限制文件读取范围在指定目录内，并校验最终路径是否在允许范围内",
    "D. 允许用户直接传入绝对路径读取文件"
   ],
   "answer": [
    "A",
    "B",
    "C"
   ],
   "explanation": "第28页路径遍历修正原则：过滤文件名中的目录穿越字符；使用随机ID映射实际文件路径；限制文件读取范围在指定目录并校验最终路径是否在允许范围内；D与限制读取范围相反。",
   "kb": "kb-u-022-023",
   "pages": [
    28
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-037",
   "qtype": "multi",
   "stem": "明文传输敏感数据的修正原则包括（）。",
   "options": [
    "A. 全站强制启用HTTPS，关闭http端口",
    "B. 敏感信息必须使用POST请求体传输，且应用层额外加密",
    "C. 密码输入使用安全密码键盘（随机乱序键盘）",
    "D. 将密码放在URL查询参数中传输",
    "E. 避免在URL、日志中暴露敏感数据"
   ],
   "answer": [
    "A",
    "B",
    "C",
    "E"
   ],
   "explanation": "第29页明文传输修正原则：全站强制启用HTTPS并关闭http端口；敏感信息使用POST请求体传输且应用层额外加密；密码输入使用安全密码键盘防止键盘记录器；避免在URL、日志中暴露敏感数据。D恰是反例场景。",
   "kb": "kb-u-022-024",
   "pages": [
    29
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-038",
   "qtype": "single",
   "stem": "关于HTML注释泄露，下列说法正确的是（）。",
   "options": [
    "A. HTML注释不会被浏览器渲染到网页源代码中",
    "B. HTML注释会被浏览器完整渲染到网页源代码中，任何用户都可以通过查看网页源代码看到",
    "C. HTML注释只有管理员可以在后台查看",
    "D. HTML注释不会包含数据库表名、内网IP等敏感信息"
   ],
   "answer": "B",
   "explanation": "第30页注释泄露原理分析：HTML注释会被浏览器完整渲染到网页源代码中，任何用户都可以通过“查看网页源代码”看到这些注释，攻击者可从中获取数据库表名、内网IP等敏感信息。",
   "kb": "kb-u-022-025",
   "pages": [
    30
   ],
   "difficulty": 1,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-039",
   "qtype": "single",
   "stem": "Web服务器上因误部署以下哪个版本控制目录，会导致完整版本历史记录和源代码泄露（）。",
   "options": [
    "A. .git目录",
    "B. /tmp目录",
    "C. /var/log目录",
    "D. /etc目录"
   ],
   "answer": "A",
   "explanation": "第31页源码泄露：开发人员将包含.svn或.git目录的代码文件夹直接复制到线上Web服务器部署，.git目录中存储了完整的版本历史记录和源代码文件副本，攻击者可通过工具还原所有源代码。",
   "kb": "kb-u-022-026",
   "pages": [
    31
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-040",
   "qtype": "single",
   "stem": "重定向未校验的修正原则是（）。",
   "options": [
    "A. 限制所有重定向的目标URL必须属于白名单中的可信域名",
    "B. 允许重定向到用户传入的任意URL",
    "C. 仅校验URL是否以http开头",
    "D. 关闭用户登录功能"
   ],
   "answer": "A",
   "explanation": "第32页重定向未校验修正原则：限制所有重定向的目标URL必须属于白名单中的可信域名；尽量不使用用户传入的URL，改用服务端固定的映射关系；对外部链接跳转增加中间确认页面。",
   "kb": "kb-u-022-027",
   "pages": [
    32
   ],
   "difficulty": 1,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-041",
   "qtype": "single",
   "stem": "密码键盘、自定义键盘属于总行安全开发能力中的（）。",
   "options": [
    "A. 客户端安全防护能力",
    "B. 输入安全防护能力",
    "C. 通讯安全防护能力",
    "D. 源码安全防护能力"
   ],
   "answer": "B",
   "explanation": "第34页总行安全开发能力：输入安全防护能力对应密码键盘、自定义键盘；客户端安全防护能力对应移动应用安全监测；通讯安全防护能力对应防篡改、防泄露；源码安全防护能力对应源码安全扫描、应用安全加固。",
   "kb": "kb-u-022-028",
   "pages": [
    34
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-042",
   "qtype": "multi",
   "stem": "移动应用安全监测平台的客户端探针实时采集的数据维度包括（）。",
   "options": [
    "A. 设备",
    "B. 系统",
    "C. 应用",
    "D. 行为",
    "E. 交易流水"
   ],
   "answer": [
    "A",
    "B",
    "C",
    "D"
   ],
   "explanation": "第35页防护原理：客户端探针实时采集应用运行过程中的设备、系统、应用、行为四个维度的数据；交易流水不属于采集维度。",
   "kb": "kb-u-022-029",
   "pages": [
    35
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-043",
   "qtype": "single",
   "stem": "密码输入安全控件的加解密顺序是（）。",
   "options": [
    "A. 加密先对称加密后非对称加密，解密先非对称解密再对称解密",
    "B. 加密先非对称加密后对称加密，解密先对称解密再非对称解密",
    "C. 加密与解密全程只使用对称加密",
    "D. 加密与解密全程只使用非对称加密"
   ],
   "answer": "A",
   "explanation": "第36页简要流程：加密时先对称加密、后非对称加密；解密时先非对称解密、再对称解密。",
   "kb": "kb-u-022-030",
   "pages": [
    36
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-044",
   "qtype": "judge",
   "stem": "密码输入安全控件使用“一次一密”对敏感信息实时加密，可有效防范重放攻击。",
   "options": [
    "正确",
    "错误"
   ],
   "answer": "正确",
   "explanation": "第36页：密码输入安全控件使用密码控件实现用户输入密码、短信验证码等敏感信息的实时加密，“一次一密”，可有效防范重放攻击。",
   "kb": "kb-u-022-030",
   "pages": [
    36
   ],
   "difficulty": 1,
   "bloom": "remember"
  },
  {
   "qid": "q-u-022-045",
   "qtype": "single",
   "stem": "自定义键盘“完全由当前App自研渲染，无法被外部劫持替换”，主要针对的防护原理是（）。",
   "options": [
    "A. 防键盘记录器",
    "B. 防输入法劫持",
    "C. 防止剪贴板窃取",
    "D. 规避输入法记忆与云端同步"
   ],
   "answer": "B",
   "explanation": "第37页自定义键盘防护原理：恶意App可劫持系统默认输入法替换成钓鱼键盘盗号，自定义键盘完全由当前App自研渲染，无法被外部劫持替换，即防输入法劫持。",
   "kb": "kb-u-022-031",
   "pages": [
    37
   ],
   "difficulty": 1,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-046",
   "qtype": "multi",
   "stem": "关于通讯安全中防篡改、防泄露所使用的国密算法及其用途，正确的有（）。",
   "options": [
    "A. SM4加密业务报文",
    "B. SM2封装会话密钥",
    "C. SM2签名实现身份可信，防伪造、防抵赖、防中间人攻击",
    "D. SM3哈希校验实现防篡改",
    "E. SM3用于业务报文加密"
   ],
   "answer": [
    "A",
    "B",
    "C",
    "D"
   ],
   "explanation": "第38页防护原理：全链路密文——SM4加密业务报文、SM2封装会话密钥；防篡改——SM3哈希校验；身份可信——SM2签名防伪造、防抵赖、防中间人攻击；E用途错误，业务报文加密使用SM4。",
   "kb": "kb-u-022-032",
   "pages": [
    38
   ],
   "difficulty": 2,
   "bloom": "understand"
  },
  {
   "qid": "q-u-022-047",
   "qtype": "single",
   "stem": "应用安全加固主要防护的攻击手段不包括（）。",
   "options": [
    "A. 逆向分析",
    "B. 二次打包",
    "C. 调试及注入",
    "D. 短信轰炸"
   ],
   "answer": "D",
   "explanation": "第39页：应用安全加固可对移动应用进行加固，实现对逆向分析、二次打包、调试及注入、应用数据窃取等攻击手段的有效防护；短信轰炸属于接口滥用类攻击。",
   "kb": "kb-u-022-033",
   "pages": [
    39
   ],
   "difficulty": 1,
   "bloom": "remember"
  }
 ]
}

ADMISSION = DATA['admission']
KB = DATA['kb']
Q = DATA['q']

# ---------- admission ----------
os.makedirs('admission', exist_ok=True)
with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
    for r in ADMISSION:
        o = {k: r[k] for k in ('unit_id', 'page', 'page_class', 'disposition', 'reason')}
        if r.get('reject_reason'):
            o['reject_reason'] = r['reject_reason']
        o['model'] = MODEL
        o['gate_version'] = GATE
        f.write(json.dumps(o, ensure_ascii=False) + '\n')

# ---------- knowledge MD ----------
os.makedirs(f'knowledge/{LEVEL}', exist_ok=True)
lines = []
lines.append('---')
lines.append(f'- unit_id: {UNIT}')
lines.append(f'- level: {LEVEL}')
lines.append(f'- course: {COURSE}')
lines.append(f'- source_pdf: {PDF}')
lines.append('- source_pages: [1, 40]')
lines.append(f'- extractor: {EXTOR}')
lines.append(f'- prompt_version: {PV}')
lines.append(f'- gate_version: {GATE}')
lines.append(f'- spec_version: {SPEC}')
lines.append('---')
lines.append('')
lines.append(f'# {COURSE} · 知识点')
lines.append('')
for e in KB:
    lines.append(f"## {e['kid']} {e['title']}")
    lines.append('')
    lines.append(f"- unit_id: {UNIT}")
    lines.append(f"- level: {LEVEL}")
    lines.append(f"- course: {COURSE}")
    lines.append(f"- source_pdf: {PDF}")
    lines.append(f"- source_pages: {e['pages']}")
    lines.append(f"- disposition: {e['disp']}")
    lines.append(f"- examability: {e['examability']}")
    lines.append(f"- page_class: {e['pcls']}")
    lines.append(f"- extractor: {EXTOR}")
    lines.append(f"- prompt_version: {PV}")
    lines.append(f"- gate_version: {GATE}")
    lines.append(f"- evidence: {e['evidence']}")
    lines.append('- verified: false')
    lines.append(f"- revision: 1")
    lines.append('')
    lines.append(f"**要点**：{e['points']}")
    lines.append('')
    lines.append('**图表转述**：')
    lines.append('')
    lines.append(e['chart'])
    lines.append('')
    lines.append(f"**易错点**：{e['traps']}")
    lines.append('')
with open(f'knowledge/{LEVEL}/{UNIT}.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

# ---------- questions JSONL ----------
os.makedirs(f'questions/{LEVEL}', exist_ok=True)
kb_pages = {e['kid']: e['pages'] for e in KB}
with open(f'questions/{LEVEL}/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
    for q in Q:
        o = {
            'id': q['qid'],
            'type': q['qtype'],
            'course_id': UNIT,
            'stem': q['stem'],
            'options': q['options'],
            'answer': q['answer'],
            'explanation': q['explanation'],
            'difficulty': q['difficulty'],
            'bloom': q['bloom'],
            'origin': 'generated',
            'source_kb_id': q['kb'],
            'source_ref': {'pdf': PDF, 'pages': q['pages']},
            'verified': False,
            'version': 1,
        }
        f.write(json.dumps(o, ensure_ascii=False) + '\n')

# ---------- notes ----------
disp_cnt = Counter(r['disposition'] for r in ADMISSION)
pc_cnt = Counter(r['page_class'] for r in ADMISSION)
qtype_cnt = Counter(q['qtype'] for q in Q)
rej_cnt = Counter(r.get('reject_reason') for r in ADMISSION if r['disposition'] == 'reject')
keep_pages = sorted(e['pages'][0] for e in KB)
reject_pages = sorted(r['page'] for r in ADMISSION if r['disposition'] == 'reject')
lines = []
lines.append(f'# {UNIT} 抽取笔记（{COURSE}，40 页）')
lines.append('')
lines.append('## 输入与流程')
lines.append(f'- 课件：`{PDF}`（40 页），网格图 `work/u-022/grids/grid01..10.jpg`，单页图 `work/u-022/pages/`。')
lines.append('- 逐批判定：每批 3 格网格图读图 → 立即落盘 admission/kb 草稿，最终由本脚本汇总产出。')
lines.append('- 证据均来自逐页视觉识别；全部知识点 verified=false，待人工复核。')
lines.append('')
lines.append('## 页面判定统计')
lines.append(f'- 总页数：{len(ADMISSION)}；处置分布：' + '、'.join(f'{k} {v}' for k, v in disp_cnt.items()))
lines.append(f'- 拒绝原因分布：' + '、'.join(f'{k} {v}' for k, v in rej_cnt.items()))
lines.append(f'- 页面类型分布：' + '、'.join(f'{k} {v}' for k, v in pc_cnt.items()))
lines.append(f'- keep 页：{keep_pages}')
lines.append(f'- reject 页：{reject_pages}')
lines.append('')
lines.append('## 知识点与题目')
lines.append(f'- 知识点 {len(KB)} 条（全部 keep+objective），编号 kb-u-022-001 ~ kb-u-022-{len(KB):03d}。')
lines.append(f'- 题目 {len(Q)} 题，题型分布：' + '、'.join(f'{k} {v}' for k, v in qtype_cnt.items()))
lines.append('- 每知识点 ≤2 题，题目均带 source_kb_id 与 source_ref，答案与解析引用原文证据。')
lines.append('')
lines.append('## 判定要点记录')
lines.append('- 第 1-3、20、33、40 页为封面/目录/过渡/结束页，按 COVER_TOC 拒绝。')
lines.append('- 第 6 页为 SQL 注入攻击示例步骤（纯示例演示），按 EXAMPLE_ONLY 拒绝；SQL 注入定义、本质与防护分别由第 5、7 页承载。')
lines.append('- 第 35-39 页为总行安全开发能力介绍：抽取防护原理/能力框架等一般性理论，平台架构图与工具界面截图细节不抽取；第 39 页为混合页（含安全扫描工具截图），仅抽取源码安全扫描与安全加固的文字理论部分。')
lines.append('- 全部理论页（攻击定义、攻击条件、防护措施、安全编码反例与修正原则）均具有明确原文证据且结论稳定，判 keep 并出题。')
lines.append('')
with open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print(f'OK: admission={len(ADMISSION)} kb={len(KB)} q={len(Q)}')
