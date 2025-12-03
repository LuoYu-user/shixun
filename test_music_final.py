# 最终音乐功能测试脚本

import os
import sys
import time

# 添加当前目录到Python路径
sys.path.insert(0, os.getcwd())

# 导入app模块
import app

# 测试函数
def test_music_stability():
    """测试音乐功能的稳定性"""
    print("=== 音乐功能稳定性测试 ===")
    print(f"测试开始时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 测试3次音乐调用
    success_count = 0
    total_calls = 3
    
    for i in range(1, total_calls + 1):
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
                
        except Exception as e:
            print(f"   ❌ 调用失败: {e}")
        
        # 等待1秒再进行下一次测试
        time.sleep(1)
    
    print(f"\n=== 测试结果统计 ===")
    print(f"总测试次数: {total_calls}")
    print(f"成功获取有效音频URL: {success_count} 次")
    print(f"成功率: {success_count / total_calls * 100}%")

if __name__ == "__main__":
    test_music_stability()
