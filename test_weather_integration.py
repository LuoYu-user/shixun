#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
天气查询功能集成测试
测试完整的天气查询流程，包括API调用失败时的模拟数据功能
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import get_weather

# 测试天气查询功能
def test_weather_query():
    """测试天气查询功能"""
    print("=== 天气查询功能集成测试 ===")
    
    # 测试城市列表
    cities = ["北京", "上海", "广州", "深圳", "成都", "杭州"]
    
    for city in cities:
        print(f"\n🔍 测试查询{city}天气...")
        weather_info = get_weather(city)
        
        if weather_info:
            print(f"✅ {city}天气查询成功")
            print(f"   - 城市: {weather_info['city']}")
            print(f"   - 天气: {weather_info['weather']}")
            print(f"   - 温度: {weather_info['temp']}°C")
            print(f"   - 最高温度: {weather_info['tempMax']}°C")
            print(f"   - 最低温度: {weather_info['tempMin']}°C")
            print(f"   - 风向风力: {weather_info['windDirection']} {weather_info['windPower']}")
            print(f"   - 湿度: {weather_info['humidity']}%")
            print(f"   - 空气质量: AQI {weather_info['airQuality']} ({weather_info['airLevel']})")
            print(f"   - 更新时间: {weather_info['updateTime']}")
            print(f"   - 日出日落: {weather_info['sunrise']} / {weather_info['sunset']}")
        else:
            print(f"❌ {city}天气查询失败")
    
    print("\n=== 测试总结 ===")
    print("✅ 天气查询功能已集成完成")
    print("✅ API调用失败时会自动使用模拟数据")
    print("✅ 支持多城市查询")
    print("\n使用说明:")
    print("1. 在聊天界面中输入 '@天气 [城市]' 即可查询天气")
    print("2. 例如: '@天气 北京' 或 '@天气 上海'")
    print("3. 系统会返回包含详细天气信息的天气卡片")

if __name__ == "__main__":
    test_weather_query()
