import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append import append

append(admission=[
 (97, 'principle_policy', 'keep', '综合公司接入总行规范：公共服务类应用接入（通过专门建设的综合经营公司接入区）与非公共服务类应用（通过行内各地外联DMZ区接入总行，严禁通过外联区、出口区直接访问总行内网）两类接入方式'),
 (98, 'principle_policy', 'keep', '综合公司接入规范之特殊接入：集团云内各综合经营公司租户所在区域视为自身网络区域延伸、与总行自有网络区域间相互隔离；境外综合经营公司接入（中银香港综合经营公司接入区独立设置、中银香港本地数据中心外联区部署专用路由器）'),
 (99, 'taxonomy_framework', 'keep', '域名解析体系之一：DNS定义、互联网域名分层规则（根、顶级域、二级域、三级域）与通用顶级域名含义、中国银行域名体系结构（一级/二级/三级域名结构与bankofchina.com、boc.cn双主域名）'),
 (100, 'taxonomy_framework', 'keep', '中国银行内网域名服务体系：内外分离（外网DNS面向互联网用户、内部DNS面向行内内网及DMZ区用户，严格物理隔离）、分级部署（总行和分行分别建设DNS系统，总行boccsys.cn、bank-of-china.com、boc.cn等二级权威服务器，分行xx.boccsys.cn、xx.bank-of-china.com等三级权威服务器）、权威DNS/缓存DNS/分DNS的职责'),
 (101, 'cover', 'reject', '结束页（"谢谢"，中国银行）', 'COVER_TOC'),
])
print('admission lines:', sum(1 for _ in open('admission/u-046.jsonl', encoding='utf-8')))
