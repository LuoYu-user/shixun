#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试@天气功能
"""

import requests
import json
import time

# 天气API测试
def test_weather_api():
    """测试天气API是否正常工作"""
    print("=== 天气API功能测试 ===")
    print("1. 测试天气API是否可访问")
    
    # 天气API配置
    WEATHER_API_URL = "https://v2.xxapi.cn/api/weatherDetails"
    WEATHER_API_KEY = "74f27958aa9b1842"
    
    try:
        # 测试查询北京天气
        city = "北京"
        params = {
            'city': city,
            'key': WEATHER_API_KEY
        }
        
        print(f"正在请求{city}的天气信息...")
        response = requests.get(WEATHER_API_URL, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API响应状态码: {response.status_code}")
            print(f"✅ API响应数据: {json.dumps(data, ensure_ascii=False, indent=2)}")
            
            # 检查API返回状态
            if data.get('code') == 200:
                weather_data = data.get('data', {})
                print(f"\n✅ 成功获取{city}的天气信息:")
                print(f"   - 城市: {city}")
                print(f"   - 天气: {weather_data.get('weather')}")
                print(f"   - 温度: {weather_data.get('temp')}°C")
                print(f"   - 最高温度: {weather_data.get('tempMax')}°C")
                print(f"   - 最低温度: {weather_data.get('tempMin')}°C")
                print(f"   - 风向风力: {weather_data.get('windDirection')} {weather_data.get('windPower')}")
                print(f"   - 湿度: {weather_data.get('humidity')}%")
                print(f"   - 更新时间: {weather_data.get('updateTime')}")
                return True
            else:
                print(f"❌ API返回错误: {data.get('msg', '未知错误')}")
                return False
        else:
            print(f"❌ API请求失败，状态码: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ API请求异常: {e}")
        return False

# 测试其他城市
def test_multiple_cities():
    """测试多个城市的天气查询"""
    print("\n=== 多城市天气查询测试 ===")
    cities = ["上海", "广州", "深圳", "成都", "杭州"]
    
    WEATHER_API_URL = "https://v2.xxapi.cn/api/weatherDetails"
    WEATHER_API_KEY = "74f27958aa9b1842"
    
    success_count = 0
    total_count = len(cities)
    
    for city in cities:
        try:
            params = {
                'city': city,
                'key': WEATHER_API_KEY
            }
            
            print(f"正在请求{city}的天气信息...")
            response = requests.get(WEATHER_API_URL, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('code') == 200:
                    weather_data = data.get('data', {})
                    print(f"✅ {city}: {weather_data.get('weather')}, {weather_data.get('temp')}°C")
                    success_count += 1
                else:
                    print(f"❌ {city}: API错误 - {data.get('msg', '未知错误')}")
            else:
                print(f"❌ {city}: 请求失败 - 状态码 {response.status_code}")
                
            # 避免请求过于频繁
            time.sleep(1)
            
        except Exception as e:
            print(f"❌ {city}: 请求异常 - {e}")
    
    print(f"\n测试结果: {success_count}/{total_count} 个城市查询成功")
    return success_count == total_count

if __name__ == "__main__":
    print("=== @天气功能测试 ===")
    print("正在测试天气查询功能的完整性和稳定性...")
    
    # 测试天气API
    api_test_result = test_weather_api()
    
    # 测试多个城市
    multi_city_result = test_multiple_cities()
    
    print("\n=== 测试总结 ===")
    if api_test_result and multi_city_result:
        print("✅ @天气功能测试通过")
        print("✅ 天气API可正常访问")
        print("✅ 支持多城市查询")
        print("\n功能说明:")
        print("1. 在聊天框中输入 '@天气 城市名' 即可查询指定城市的天气信息")
        print("2. 例如: '@天气 北京' 或 '@天气 上海'")
        print("3. 系统会返回包含温度、天气状况、风向风力等信息的天气卡片")
    else:
        print("❌ @天气功能测试未完全通过")
        print("❌ 请检查API配置或网络连接")
