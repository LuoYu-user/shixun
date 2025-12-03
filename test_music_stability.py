import requests
import time

# 测试多次音乐API调用
def test_multiple_music_api_calls():
    print("=== 连续多次音乐API调用测试 ===")
    print(f"测试时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    from app import get_random_music
    
    for i in range(1, 6):
        print(f"\n🔄 第 {i} 次调用get_random_music()")
        start_time = time.time()
        
        music_info = get_random_music()
        
        end_time = time.time()
        print(f"   响应时间: {end_time - start_time:.2f} 秒")
        print(f"   歌曲名称: {music_info.get('name', '未知')}")
        print(f"   歌手: {music_info.get('singer', '未知')}")
        print(f"   封面URL: {music_info.get('image', '无')}")
        print(f"   音频URL: {music_info.get('url', '无')}")
        
        if music_info.get('url') and len(music_info.get('url')) > 10:
            print("   ✅ 音频URL有效")
        else:
            print("   ❌ 音频URL无效或为空")
        
        # 等待2秒再进行下一次测试，避免API请求过于频繁
        time.sleep(2)
    
    print("\n=== 音乐API调用测试完成 ===")

# 直接测试各个音乐API的可用性
def test_individual_apis():
    print("\n=== 各个音乐API独立测试 ===")
    
    import requests
    
    # 测试一些免费音乐API
    test_apis = [
        {
            'name': '韩小韩网易云随机歌曲API',
            'url': 'https://api.vvhan.com/api/music',
            'headers': {'User-Agent': 'Mozilla/5.0'}
        },
        {
            'name': '酷我音乐API',
            'url': 'https://v2.xxapi.cn/api/randomkuwo',
            'headers': {'User-Agent': 'Mozilla/5.0'}
        },
        {
            'name': '备用音乐API',
            'url': 'https://api.lwl12.com/music/api.php?types=rand',
            'headers': {'User-Agent': 'Mozilla/5.0'}
        }
    ]
    
    for api in test_apis:
        print(f"\n🔍 测试API: {api['name']}")
        print(f"   URL: {api['url']}")
        
        try:
            # 增加超时设置，避免长时间阻塞
            response = requests.get(api['url'], headers=api['headers'], timeout=8)
            print(f"   状态码: {response.status_code}")
            
            if response.status_code == 200:
                # 先检查响应内容类型
                content_type = response.headers.get('Content-Type', '')
                print(f"   响应类型: {content_type}")
                
                if 'json' in content_type:
                    try:
                        data = response.json()
                        print(f"   响应数据类型: {type(data)}")
                        print(f"   响应数据: {data}")
                        print("   ✅ API请求成功")
                    except ValueError:
                        print("   ❌ 响应不是有效的JSON格式")
                        print(f"   响应内容: {response.text[:100]}...")
                else:
                    print("   ❌ 响应不是JSON格式")
                    print(f"   响应内容: {response.text[:100]}...")
            else:
                print("   ❌ API请求失败")
                
        except requests.exceptions.Timeout:
            print("   ⏱️  API请求超时")
        except requests.exceptions.RequestException as e:
            print(f"   ❌ API请求异常: {e}")
        except Exception as e:
            print(f"   ❌ 未知异常: {e}")
        
        # 短暂延迟，避免请求过于密集
        time.sleep(1)

if __name__ == "__main__":
    print("=== @音乐一下功能稳定性测试 ===")
    
    # 测试1: 独立API可用性测试
    test_individual_apis()
    
    # 测试2: 多次音乐API调用
    test_multiple_music_api_calls()
    
    print("\n=== 所有测试完成 ===")
