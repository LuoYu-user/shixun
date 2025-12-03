import requests
import random
import time

# 服务器配置
SERVER_URL = 'http://127.0.0.1:12345'
LOGIN_URL = f'{SERVER_URL}/login'

print("=== @音乐一下功能测试 ===")
print("1. 请确保服务器已在 http://127.0.0.1:12345 运行")
print("2. 打开浏览器访问服务器地址")
print("3. 登录账号（默认: admin / 123456）")
print("4. 在聊天框中发送 '@音乐一下' 消息")
print("5. 观察是否显示音乐卡片（包含封面、歌名和播放器）")
print("\n=== 音乐API直接测试 ===")

# 直接测试音乐API
music_api_url = 'https://v2.xxapi.cn/api/randomkuwo'
headers = {'User-Agent': 'xiaoxiaoapi/1.0.0'}

try:
    response = requests.get(music_api_url, headers=headers, timeout=10)
    print(f"响应状态码: {response.status_code}")
    print(f"原始响应: {response.text}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"解析后的数据: {result}")
        if result.get('code') == 200:
            data = result.get('data')
            print("✅ 音乐API调用成功！")
            print(f"   歌曲名称: {data.get('name')}")
            print(f"   歌手: {data.get('singer')}")
            print(f"   封面URL: {data.get('image')}")
            print(f"   音频URL: {data.get('url')}")
            print("\n功能说明:")
            print("- 发送 '@音乐一下' 后，系统会调用此API获取随机音乐")
            print("- 音乐信息会显示在聊天界面的音乐卡片中")
            print("- 音乐卡片包含专辑封面、歌曲名称、歌手信息和音乐播放器")
        else:
            print(f"❌ API返回错误: {result.get('msg')}")
    else:
        print(f"❌ API请求失败，状态码: {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"❌ API请求异常: {e}")
    print("请检查网络连接或API地址是否正确")
except ValueError as e:
    print(f"❌ JSON解析错误: {e}")

print("\n=== 测试完成 ===")
print("请在浏览器中手动测试聊天界面的@音乐一下功能")
