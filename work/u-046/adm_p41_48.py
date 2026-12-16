import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from append import append

append(admission=[
 (41, 'taxonomy_framework', 'keep', '电力模组（供配电系统的预制化）：集成变压器、配电柜、UPS与智能监控的模块化单元，实现工厂预制、现场组装；四项优势（省空间、高可靠、快部署、高智能）'),
 (42, 'comparison', 'keep', '高压直流供电HVDC：传统交流UPS供电链路（AC-DC-AC-DC，效率70-80%）与HVDC 12V系统（AC-DC-DC，效率90%以上，降低10-20%电力消耗）的对比与示意图'),
 (43, 'principle_policy', 'keep', 'HVDC核心优势（极致能效、显著降低综合成本、支持超高功率密度）与应用前景（AI数据中心供电新标准、高密度计算场景全覆盖）'),
 (44, 'mechanism_process', 'keep', '封闭冷热通道技术：传统机房痛点（冷热混流严重、制冷效率低下、PUE高居难降）、封闭冷热通道四要点（送风方式、运行效率、适用场景、应用案例）与实施关键点（天窗联动、照明感应、传感器布局、配件预设）'),
 (45, 'mechanism_process', 'keep', '氟泵变频空调：自然冷源高效利用（定频空调、变频空调、氟泵变频空调、安装条件）与适配场景六项（北方严寒优势、缺水地区首选、渐进改造路径、全链路变频、工况匹配、低温冷量）'),
 (46, 'mechanism_process', 'keep', '间接蒸发冷却技术原理：水蒸发吸热+非接触换热，干/湿/混合三模式智能运行及三种模式的适用室外条件'),
 (47, 'principle_policy', 'keep', '间接蒸发冷却适用场景（干燥地区全模式运行、潮湿地区结合机械制冷优化）与实施前提（土建前置、占地较大、供水保障、模式适配）'),
 (48, 'mechanism_process', 'keep', '制冷能耗占比与蒸汽压缩制冷循环原理（冷凝器、膨胀阀、蒸发器、压缩机四部件），以及冷却塔自然冷却与蒸发自然冷却两种自然冷却方式'),
])
print('admission lines:', sum(1 for _ in open('admission/u-046.jsonl', encoding='utf-8')))
