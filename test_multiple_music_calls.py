import requests
import time

# 测试多次连续调用音乐API
def test_multiple_music_api_calls():
    print("=== 连续多次音乐API调用测试 ===")
    print(f"测试时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # 定义API配置
    music_apis = [
        {
            'name': '酷我音乐API',
            'url': 'https://v2.xxapi.cn/api/randomkuwo',
            'headers': {'User-Agent': 'xiaoxiaoapi/1.0.0'},
            'type': 'kuwo'
        },
        {
            'name': 'API开放平台-网易云',
            'url': 'https://api.apiopen.top/api/getWangYiYunMusic?type=new&page=1&count=1',
            'headers': {'User-Agent': 'Mozilla/5.0'},
            'type': 'netease'
        }
    ]
    
    # 连续测试5次API调用
    for i in range(1, 6):
        print(f"🔄 第 {i} 次调用")
        print(f"   时间: {time.strftime('%H:%M:%S')}")
        
        for api in music_apis:
            print(f"   📌 {api['name']}")
            try:
                response = requests.get(api['url'], headers=api['headers'], timeout=10)
                print(f"   状态码: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"   API响应码: {data.get('code')}")
                    
                    # 解析音乐信息
                    music_info = None
                    if api['type'] == 'kuwo':
                        if data.get('code') == 200:
                            music_info = data.get('data', {})
                    elif api['type'] == 'netease':
                        if data.get('code') == 200:
                            result_list = data.get('result', {}).get('list', [])
                            if result_list:
                                music_info = {
                                    'name': result_list[0].get('name'),
                                    'singer': result_list[0].get('singer'),
                                    'image': result_list[0].get('picUrl'),
                                    'url': result_list[0].get('url')
                                }
                    
                    if music_info:
                        # 清理URL
                        if 'url' in music_info:
                            music_info['url'] = music_info['url'].strip().strip('"')
                        if 'image' in music_info:
                            music_info['image'] = music_info['image'].strip().strip('"')
                        
                        print(f"   歌曲名称: {music_info.get('name', '未知')}")
                        print(f"   歌手: {music_info.get('singer', '未知')}")
                        print(f"   封面URL: {music_info.get('image', '无')}")
                        print(f"   音频URL: {music_info.get('url', '无')}")
                        
                        # 检查URL有效性
                        if music_info.get('url') and len(music_info['url']) > 10:
                            print("   ✅ 音频URL有效")
                        else:
                            print("   ❌ 音频URL无效或为空")
                    else:
                        print("   ❌ 无法解析音乐信息")
                else:
                    print(f"   ❌ API请求失败")
            except Exception as e:
                print(f"   ❌ 请求异常: {e}")
            
            print()  # 分隔不同API的输出
        
        # 每次调用间隔3秒，避免过于频繁
        time.sleep(3)
        print("-" * 50)
        
    print("=== 测试完成 ===")

# 运行测试
if __name__ == "__main__":
    test_multiple_music_api_calls()
