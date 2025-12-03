# 简单的音乐功能测试脚本

import os
import sys
import time

# 添加当前目录到Python路径
sys.path.insert(0, os.getcwd())

# 导入app模块
import app

# 导入本地音乐模块
import local_music

# 测试函数
def test_multiple_music_calls():
    """测试多次调用音乐功能"""
    print("=== 测试多次音乐调用功能 ===")
    print(f"测试开始时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 初始化本地音乐
    local_music.init_local_music()
    
    # 测试5次音乐调用
    success_count = 0
    empty_url_count = 0
    
    for i in range(1, 6):
        print(f"\n🔄 第 {i} 次调用 get_random_music()")
        
        try:
            start_time = time.time()
            music_info = app.get_random_music()
            end_time = time.time()
            
            print(f"   响应时间: {end_time - start_time:.2f} 秒")
            print(f"   歌曲名称: {music_info.get('name', '未知')}")
            print(f"   歌手: {music_info.get('singer', '未知')}")
            print(f"   封面URL: {music_info.get('image', '无')}")
            print(f"   音频URL: {music_info.get('url', '无')}")
            
            if music_info.get('url') and len(music_info.get('url')) > 10:
                print("   ✅ 成功获取有效音频URL")
                success_count += 1
            else:
                print("   ❌ 音频URL无效或为空")
                empty_url_count += 1
                
        except Exception as e:
            print(f"   ❌ 调用失败: {e}")
        
        # 等待2秒再进行下一次测试
        time.sleep(2)
    
    print(f"\n=== 测试结果统计 ===")
    print(f"总测试次数: 5")
    print(f"成功获取有效音频URL: {success_count} 次")
    print(f"音频URL无效或为空: {empty_url_count} 次")
    print(f"成功率: {success_count / 5 * 100}%")

if __name__ == "__main__":
    test_multiple_music_calls()
