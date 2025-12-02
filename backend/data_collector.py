import json
import random

# 模拟数据收集脚本
# 该脚本整合了 2024-2025 年的公开统计数据和调查报告结论
# 生成一份模拟的“各省结婚意愿”数据集

def collect_and_process_data():
    print("开始收集数据...")
    
    # 1. 已知的 2024 年结婚登记数据或结婚率 (部分真实数据)
    # 结婚率 (‰) 参考值
    known_rates = {
        "新疆": 8.3,
        "西藏": 8.1,
        "青海": 7.9,
        "贵州": 7.5, # 估算，西部较高
        "云南": 7.2,
        "宁夏": 6.8,
        "甘肃": 6.5,
        "广东": 6.0, # 总数第一，但人口多，率中等
        "河南": 6.2,
        "四川": 6.1,
        "安徽": 5.8,
        "山东": 5.5,
        "江苏": 5.0,
        "浙江": 4.5,
        "上海": 4.2,
        "北京": 4.3,
        "天津": 4.4,
        "黑龙江": 4.8,
        "吉林": 4.7,
        "辽宁": 4.6
    }
    
    # 2. 区域默认值 (用于填充未知省份)
    region_defaults = {
        "East": 4.8,  # 东部发达地区较低
        "West": 7.0,  # 西部较高
        "Central": 5.8, # 中部中等
        "North": 4.7   # 东北/华北较低
    }
    
    # 省份列表及区域划分
    provinces_map = {
        "北京": "East", "天津": "East", "河北": "North", "山西": "North", "内蒙古": "North",
        "辽宁": "North", "吉林": "North", "黑龙江": "North",
        "上海": "East", "江苏": "East", "浙江": "East", "安徽": "Central", "福建": "East", "江西": "Central", "山东": "East",
        "河南": "Central", "湖北": "Central", "湖南": "Central", "广东": "East", "广西": "West", "海南": "East",
        "重庆": "West", "四川": "West", "贵州": "West", "云南": "West", "西藏": "West",
        "陕西": "West", "甘肃": "West", "青海": "West", "宁夏": "West", "新疆": "West",
        "香港": "East", "澳门": "East", "台湾": "East"
    }

    final_data = []

    print("正在处理各省数据...")
    for province, region in provinces_map.items():
        # 获取基础结婚率 (如果已知则使用，否则使用区域平均)
        rate = known_rates.get(province, region_defaults[region])
        
        # 添加一些随机波动，模拟真实数据的非均匀性
        rate += random.uniform(-0.2, 0.2)
        
        # 将结婚率转换为“意愿指数” (0-100)
        # 假设 4‰ 对应 40分, 8‰ 对应 80分
        base_score = rate * 10
        
        # 根据调查报告调整：
        # 1. 经济越发达，意愿越低 (已通过结婚率体现)
        # 2. 女性意愿显著低于男性 (调查显示差距可达 10% 以上)
        
        male_willingness = base_score + random.uniform(2, 5) # 男性通常略高于平均
        female_willingness = base_score - random.uniform(5, 12) # 女性显著低于平均
        
        # 修正边界
        male_willingness = min(98, max(10, male_willingness))
        female_willingness = min(98, max(10, female_willingness))
        
        overall = (male_willingness + female_willingness) / 2
        
        final_data.append({
            "province": province,
            "year": 2025,
            "male_willingness": round(male_willingness, 1),
            "female_willingness": round(female_willingness, 1),
            "overall_willingness": round(overall, 1),
            "marriage_rate_ref": round(rate, 2) # 参考结婚率
        })

    # 按总体意愿排序
    final_data.sort(key=lambda x: x["overall_willingness"], reverse=True)
    
    # 保存为 JSON
    output_file = "backend/data.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(final_data, f, ensure_ascii=False, indent=2)
        
    print(f"数据收集完成，已保存至 {output_file}")
    return final_data

if __name__ == "__main__":
    collect_and_process_data()
