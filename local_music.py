# 本地音乐管理模块
import os
import random

# 本地音乐文件目录
LOCAL_MUSIC_DIR = os.path.join(os.getcwd(), 'music')

# 本地音乐列表
LOCAL_MUSIC_LIST = []

# 初始化本地音乐列表
def init_local_music():
    """初始化本地音乐列表"""
    global LOCAL_MUSIC_LIST
    LOCAL_MUSIC_LIST = []
    
    # 检查本地音乐目录是否存在
    if not os.path.exists(LOCAL_MUSIC_DIR):
        os.makedirs(LOCAL_MUSIC_DIR)
        return
    
    # 支持的音乐文件格式
    music_formats = ['.mp3', '.wav', '.ogg', '.flac']
    
    # 扫描目录获取音乐文件
    for filename in os.listdir(LOCAL_MUSIC_DIR):
        if any(filename.endswith(fmt) for fmt in music_formats):
            # 简单解析歌曲名和歌手（假设文件名格式为 "歌手 - 歌曲名.mp3"）
            song_info = filename.split(' - ', 1)
            if len(song_info) == 2:
                singer = song_info[0]
                name = song_info[1].rsplit('.', 1)[0]
            else:
                singer = '本地歌手'
                name = filename.rsplit('.', 1)[0]
            
            # 添加到本地音乐列表
            LOCAL_MUSIC_LIST.append({
                'name': name,
                'singer': singer,
                'url': f'/music/{filename}',  # 音乐文件的URL路径
                'image': '/static/images/default_cover.png'  # 默认封面图片
            })
    
    print(f"已加载 {len(LOCAL_MUSIC_LIST)} 首本地音乐")

# 获取随机本地音乐
def get_random_local_music():
    """获取随机本地音乐"""
    if not LOCAL_MUSIC_LIST:
        init_local_music()
    
    if not LOCAL_MUSIC_LIST:
        return None
    
    return random.choice(LOCAL_MUSIC_LIST)

# 获取本地音乐数量
def get_local_music_count():
    """获取本地音乐数量"""
    if not LOCAL_MUSIC_LIST:
        init_local_music()
    
    return len(LOCAL_MUSIC_LIST)

# 初始化本地音乐
init_local_music()
