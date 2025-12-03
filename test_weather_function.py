# 测试get_weather函数
import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import get_weather, get_mock_weather
import time

def test_weather_functions():
    print("测试天气函数...")
    
    # 测试get_mock_weather函数
    print("\n测试get_mock_weather函数:")
    mock_weather = get_mock_weather("北京")
    print(f"模拟天气数据: {mock_weather}")
    print(f"城市: {mock_weather.get('city')}")
    print(f"温度: {mock_weather.get('temp')}")
    print(f"天气: {mock_weather.get('weather')}")
    print(f"更新时间: {mock_weather.get('updateTime')}")
    
    # 测试get_weather函数（应该返回模拟数据，因为API需要绑定手机号）
    print("\n测试get_weather函数:")
    real_weather = get_weather("北京")
    print(f"天气数据: {real_weather}")
    if real_weather:
        print(f"城市: {real_weather.get('city')}")
        print(f"温度: {real_weather.get('temp')}")
        print(f"天气: {real_weather.get('weather')}")
        print(f"更新时间: {real_weather.get('updateTime')}")
    else:
        print("获取天气信息失败")
    
    # 测试多个城市
    print("\n测试多个城市:")
    cities = ["北京", "上海", "广州", "深圳", "成都"]
    for city in cities:
        weather = get_weather(city)
        print(f"{city}: {weather.get('weather')}, {weather.get('temp')}°C")

if __name__ == "__main__":
    test_weather_functions()
