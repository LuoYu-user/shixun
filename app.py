from flask import Flask, render_template, request, redirect, session, jsonify, Response, send_from_directory
from flask_socketio import SocketIO, emit, join_room, leave_room
import config
import time
import json
import openai
from openai import OpenAI
import re
import requests
import random
import os
# 导入本地音乐管理模块
import local_music

# 配置SiliconFlow AI API
AI_API_KEY = "sk-ttthhuumalnhthkgyciiggbgnohtjdbojklbzevypjgzgszf"
AI_MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
AI_API_BASE = "https://api.siliconflow.cn/v1/"

# 配置音乐API（添加更多备用API）
MUSIC_APIS = [
    {
        'name': '韩小韩网易云音乐API',
        'url': 'https://api.vvhan.com/api/music',
        'headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        },
        'type': 'vvhan'
    },
    {
        'name': '酷我音乐API',
        'url': 'https://v2.xxapi.cn/api/randomkuwo',
        'headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        },
        'type': 'kuwo'
    }
]

# 初始化OpenAI客户端
client = OpenAI(
    api_key=AI_API_KEY,
    base_url=AI_API_BASE
)

app = Flask(__name__)
app.config.from_object(config)

# 配置静态文件夹
app.config['STATIC_FOLDER'] = 'static'

# 本地音乐目录
LOCAL_MUSIC_DIR = os.path.join(os.getcwd(), 'music')

# 确保目录存在
if not os.path.exists(LOCAL_MUSIC_DIR):
    os.makedirs(LOCAL_MUSIC_DIR)

# 确保默认封面图片目录存在
default_cover_dir = os.path.join(app.config['STATIC_FOLDER'], 'images')
if not os.path.exists(default_cover_dir):
    os.makedirs(default_cover_dir)

# 存储在线用户信息
online_users = {}

# 聊天历史记录
chat_history = []

# 获取随机音乐信息
def get_random_music():
    """
    从音乐API获取随机音乐信息，支持多个备用API，增加重试机制确保返回有效URL
    """
    max_retries = 5  # 最大重试次数
    retry_count = 0
    
    while retry_count < max_retries:
        # 优先检查本地音乐
        local_music_count = local_music.get_local_music_count()
        if local_music_count > 0:
            print(f"发现本地音乐，数量: {local_music_count}")
            local_song = local_music.get_random_local_music()
            if local_song:
                print(f"使用本地音乐: {local_song['name']} - {local_song['singer']}")
                return local_song
        
        # 如果没有本地音乐，尝试使用外部API
        print("没有找到本地音乐，尝试使用外部API...")
        
        for api in MUSIC_APIS:
            try:
                print(f"正在尝试API: {api['name']} - {api['url']}")
                response = requests.get(api['url'], headers=api['headers'], timeout=5)
                print(f"API {api['name']} 响应状态码: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"API {api['name']} 响应数据: {data}")
                    
                    # 处理不同API的响应格式
                    music_info = {}
                    
                    if api['type'] == 'vvhan':
                        # 韩小韩网易云音乐API格式
                        if data.get('success'):
                            music_info = {
                                'name': data.get('data', {}).get('title'),
                                'singer': data.get('data', {}).get('author'),
                                'image': data.get('data', {}).get('pic'),
                                'url': data.get('data', {}).get('url')
                            }
                    elif api['type'] == 'kuwo':
                        # 酷我音乐API格式
                        if data.get('code') == 200:
                            music_info = data.get('data', {})
                            # 清理URL并验证有效性
                            if music_info and 'url' in music_info:
                                music_info['url'] = music_info['url'].strip().strip('"')
                                if music_info['url'] and len(music_info['url']) > 10:
                                    print(f"✅ 从API {api['name']} 获取到有效音乐: {music_info['name']} - {music_info['singer']}")
                                    return music_info
                                    
                    elif api['type'] == 'lwl12':
                        # lwl12音乐API格式
                        if data.get('code') == 200:
                            music_info = {
                                'name': data.get('title'),
                                'singer': data.get('author'),
                                'image': data.get('pic'),
                                'url': data.get('url')
                            }
                            
                    elif api['type'] == 'netease_cloud':
                        # 网易云音乐API格式
                        songs = data.get('result', {}).get('songs', [])
                        if songs:
                            song = songs[0]
                            music_info = {
                                'name': song.get('name'),
                                'singer': ','.join([artist.get('name') for artist in song.get('artists', [])]),
                                'image': song.get('album', {}).get('picUrl'),
                                'url': f"https://music.163.com/song/media/outer/url?id={song.get('id')}.mp3"
                            }
                    
                    # 清理URL中的空格和引号并验证有效性
                    if music_info:
                        if 'url' in music_info:
                            music_info['url'] = music_info['url'].strip().strip('"')
                        if 'image' in music_info:
                            music_info['image'] = music_info['image'].strip().strip('"')
                    
                        # 验证URL是否有效
                        if music_info.get('url') and len(music_info['url']) > 10:
                            print(f"✅ 从API {api['name']} 获取到有效音乐: {music_info['name']} - {music_info['singer']}")
                            return music_info
            except Exception as e:
                print(f"使用API {api['name']} 获取音乐信息失败: {e}")
        
        # 增加重试计数
        retry_count += 1
        print(f"第 {retry_count} 次重试获取音乐信息")
        # 等待1秒后重试
        time.sleep(1)
    
    # 如果所有API都失败且达到最大重试次数，返回带基本信息的音乐数据
    print("❌ 所有音乐API都无法提供有效音频URL")
    return {
        'name': '未知歌曲',
        'singer': '未知歌手',
        'image': 'https://via.placeholder.com/100',
        'url': ''
    }

def get_weather(city):
    """
    获取指定城市的天气信息
    参数:
        city: 城市名称
    返回:
        天气信息字典，如果失败返回模拟数据
    """
    # 天气API配置
    WEATHER_API_URL = "https://v2.xxapi.cn/api/weatherDetails"
    WEATHER_API_KEY = "74f27958aa9b1842"
    
    try:
        # 构建请求参数
        params = {
            'city': city,
            'key': WEATHER_API_KEY
        }
        
        # 发送请求
        print(f"正在请求{city}的天气信息...")
        response = requests.get(WEATHER_API_URL, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print(f"天气API响应数据: {data}")
            
            # 检查API返回状态
            if data.get('code') == 200:
                weather_data = data.get('data', {})
                
                # 提取关键天气信息
                weather_info = {
                    'city': city,
                    'weather': weather_data.get('weather'),
                    'temp': weather_data.get('temp'),
                    'tempMax': weather_data.get('tempMax'),
                    'tempMin': weather_data.get('tempMin'),
                    'windDirection': weather_data.get('windDirection'),
                    'windPower': weather_data.get('windPower'),
                    'humidity': weather_data.get('humidity'),
                    'updateTime': weather_data.get('updateTime'),
                    'airQuality': weather_data.get('airQuality', {}).get('aqi', 'N/A'),
                    'airLevel': weather_data.get('airQuality', {}).get('level', 'N/A'),
                    'sunrise': weather_data.get('sunrise'),
                    'sunset': weather_data.get('sunset')
                }
                
                print(f"✅ 成功获取{city}的天气信息")
                return weather_info
            else:
                print(f"❌ 天气API返回错误: {data.get('msg', '未知错误')}")
                # API调用失败，返回模拟数据
                return get_mock_weather(city)
        else:
            print(f"❌ 天气API请求失败，状态码: {response.status_code}")
            # API调用失败，返回模拟数据
            return get_mock_weather(city)
    except Exception as e:
        print(f"❌ 获取天气信息时发生异常: {e}")
        # API调用失败，返回模拟数据
        return get_mock_weather(city)

def get_mock_weather(city):
    """
    获取模拟天气数据
    参数:
        city: 城市名称
    返回:
        模拟天气信息字典
    """
    print(f"📋 使用{city}的模拟天气数据")
    
    # 模拟天气数据
    mock_data = {
        'city': city,
        'weather': '晴',
        'temp': '25',
        'tempMax': '30',
        'tempMin': '20',
        'windDirection': '东南',
        'windPower': '3级',
        'humidity': '60',
        'updateTime': time.strftime("%Y-%m-%d %H:%M:%S"),
        'airQuality': '50',
        'airLevel': '优',
        'sunrise': '06:00',
        'sunset': '18:00'
    }
    
    return mock_data

# 创建SocketIO实例，只允许轮询方式
socketio = SocketIO(app, 
                   cors_allowed_origins='*', 
                   transports=['polling'], 
                   async_mode='threading', 
                   allow_upgrades=False, 
                   ping_timeout=60, 
                   ping_interval=25, 
                   http_compression=False, 
                   websocket=False)

@app.route('/')
def index():
    """首页重定向到登录页面"""
    return redirect('/login')

@app.route('/test')
def test_socket():
    """Socket连接测试页面"""
    return render_template('test_socket.html')

@app.route('/api/test')
def api_test():
    """简单的API测试端点"""
    import json
    return jsonify({
        'status': 'ok',
        'message': '服务器响应正常',
        'timestamp': time.time()
    })

@app.route('/test/weather')
def test_weather():
    """测试天气功能的路由"""
    # 模拟一个天气查询
    room = 'test'
    username = 'test_user'
    message = '@天气 北京'
    
    # 调用handle_message函数的天气处理部分
    try:
        from flask_socketio import emit
        
        # 提取城市名称
        parts = message.strip().split()
        if len(parts) < 2:
            return jsonify({"error": "请使用@天气 [城市]格式查询天气，例如：@天气 北京"})
        
        city = parts[1]
        
        # 获取天气信息
        weather_info = get_weather(city)
        
        if weather_info:
            # 返回天气信息
            return jsonify({
                "success": True,
                "username": username,
                "weather_info": weather_info,
                "type": "weather",
                "content": message
            })
        else:
            return jsonify({"error": f"获取{city}的天气信息失败，请稍后再试。"})
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/login', methods=['GET', 'POST'])
def login():
    """登录页面"""
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        server = request.form['server']
        
        # 验证用户名、密码和服务器选择
        if not username:
            return render_template('login.html', servers=config.SERVERS, error='请输入昵称')
            
        if password != config.FIXED_PASSWORD:
            return render_template('login.html', servers=config.SERVERS, error='密码错误')
            
        if server not in config.SERVERS:
            return render_template('login.html', servers=config.SERVERS, error='请选择有效的服务器')
            
        # 存储用户信息到会话
        session['username'] = username
        session['server'] = server
        
        return redirect('/chat')
        
    return render_template('login.html', servers=config.SERVERS)

@app.route('/chat')
def chat():
    """聊天室页面"""
    if 'username' not in session:
        return redirect('/login')
    
    # 获取当前在线用户列表（仅当前房间）
    current_users = list(set([user['username'] for user in online_users.values()]))
    
    # 获取当前时间
    from datetime import datetime
    now = datetime.now()
    time_string = now.strftime('%H:%M')
    
    # 初始消息历史（可以从数据库或其他存储中获取）
    messages = [
        {'type': 'system', 'content': '欢迎来到OODaiP聊天室！', 'time': time_string}
    ]
    
    return render_template('chat.html', username=session['username'], server=session['server'], 
                           online_users=current_users, messages=messages, socketio_transports='["polling"]')

@app.route('/logout')
def logout():
    """退出登录"""
    session.clear()
    return redirect('/login')

@app.route('/api/servers')
def get_servers():
    """获取服务器列表API"""
    return jsonify(config.SERVERS)

# 本地音乐文件路由
@app.route('/music/<filename>')
def music_file(filename):
    """提供本地音乐文件下载"""
    return send_from_directory(LOCAL_MUSIC_DIR, filename)

# 静态文件路由优化
@app.route('/static/images/default_cover.png')
def default_cover():
    """提供默认音乐封面"""
    return send_from_directory(os.path.join(app.config['STATIC_FOLDER'], 'images'), 'default_cover.png')

# WebSocket事件处理
@socketio.on('connect')
def handle_connect():
    """处理客户端连接事件"""
    # 从session或query参数中获取用户名
    if 'username' in session:
        username = session['username']
    elif request.args and 'username' in request.args:
        username = request.args['username']
    else:
        return False  # 未登录用户拒绝连接
    
    room = 'general'  # 默认房间
    
    # 加入房间
    join_room(room)
    
    # 存储用户连接信息
    online_users[request.sid] = {
        'username': username,
        'room': room
    }
    
    # 通知房间内其他用户
    emit('receive_message', {
        'content': f'{username} 加入了聊天室',
        'type': 'system'
    }, room=room)
    
    # 发送当前在线用户列表
    current_users = list(set([user['username'] for user in online_users.values()]))
    emit('update_users', current_users, room=room)

@socketio.on('disconnect')
def handle_disconnect():
    """处理客户端断开连接事件"""
    if request.sid in online_users:
        user_info = online_users[request.sid]
        username = user_info['username']
        room = user_info['room']
        
        # 从在线用户列表中移除
        del online_users[request.sid]
        
        # 通知房间内其他用户
        emit('receive_message', {
            'content': f'{username} 离开了聊天室',
            'type': 'system'
        }, room=room)
        
        # 发送更新后的在线用户列表
        current_users = list(set([user['username'] for user in online_users.values()]))
        emit('update_users', current_users, room=room)

@socketio.on('send_message')
def handle_message(message_data):
    """处理客户端发送的消息"""
    # 添加调试信息
    print(f"收到消息: {message_data}")
    
    if request.sid not in online_users:
        print(f"用户不在在线列表中: {request.sid}")
        return
    
    username = online_users[request.sid]['username']
    room = online_users[request.sid]['room']
    message = message_data['content']
    
    print(f"处理消息 - 用户名: {username}, 房间: {room}, 内容: {message}")
    
    # 处理@功能
    if '@成小理' in message:
        # 提取@成小理后的消息内容
        ai_message = re.sub(r'@成小理\s*', '', message).strip()
        
        # 如果有实际内容，转发给AI处理
        if ai_message:
            # 广播原始消息给房间内所有用户
            emit('receive_message', {
                'username': username,
                'content': message,
                'type': 'user'
            }, room=room)
            
            # 通知客户端开始接收AI回复
            emit('ai_response_start', {
                'username': '成小理',
                'type': 'ai'
            }, room=room)
            
            try:
                # 调用AI API获取响应
                completion = client.chat.completions.create(
                    model=AI_MODEL_NAME,
                    messages=[
                        {"role": "system", "content": "你是成小理，一个友好的AI助手。"},
                        {"role": "user", "content": ai_message}
                    ],
                    stream=True  # 使用流式响应
                )
                
                # 处理流式响应
                ai_response = ""
                for chunk in completion:
                    if chunk.choices[0].delta.content is not None:
                        ai_response_chunk = chunk.choices[0].delta.content
                        ai_response += ai_response_chunk
                        
                        # 发送部分响应给客户端
                        emit('ai_response_chunk', {
                            'username': '成小理',
                            'content': ai_response_chunk,
                            'type': 'ai'
                        }, room=room)
                
                # 通知客户端AI回复完成
                emit('ai_response_end', {
                    'username': '成小理',
                    'content': ai_response,
                    'type': 'ai'
                }, room=room)
                
            except Exception as e:
                print(f"AI API调用错误: {e}")
                # 发送错误消息
                emit('receive_message', {
                    'username': '系统',
                    'content': 'AI回复失败，请稍后再试。',
                    'type': 'system'
                }, room=room)
        
        print(f"消息已广播到房间: {room}")
        return
    
    # 处理@天气功能
    elif message.strip().startswith('@天气'):
        # 提取城市名称
        parts = message.strip().split()
        if len(parts) < 2:
            # 没有提供城市名称
            emit('receive_message', {
                'username': '系统',
                'content': '请使用@天气 [城市]格式查询天气，例如：@天气 北京',
                'type': 'system'
            }, room=room)
            return
        
        city = parts[1]
        
        # 广播原始消息给房间内所有用户
        emit('receive_message', {
            'username': username,
            'content': message,
            'type': 'user'
        }, room=room)
        
        # 获取天气信息
        weather_info = get_weather(city)
        
        if weather_info:
            # 发送天气信息给客户端
            emit('receive_weather', {
                'username': username,
                'weather_info': weather_info,
                'type': 'weather',
                'content': message  # 添加消息内容字段
            }, room=room)
        else:
            # 发送错误消息
            emit('receive_message', {
                'username': '系统',
                'content': f'获取{city}的天气信息失败，请稍后再试。',
                'type': 'system'
            }, room=room)
        
        print(f"天气消息已广播到房间: {room}")
        return
    
    # 处理@音乐一下功能
    elif message.strip() == '@音乐一下':
        # 广播原始消息给房间内所有用户
        emit('receive_message', {
            'username': username,
            'content': message,
            'type': 'user'
        }, room=room)
        
        # 获取随机音乐信息
        music_info = get_random_music()
        
        if music_info:
            # 发送音乐信息给客户端
            emit('receive_music', {
                'username': username,
                'music_info': music_info,
                'type': 'music'
            }, room=room)
        else:
            # 发送错误消息
            emit('receive_message', {
                'username': '系统',
                'content': '获取音乐失败，请稍后再试。',
                'type': 'system'
            }, room=room)
        
        print(f"音乐消息已广播到房间: {room}")
        return
    
    # 普通消息处理
    # 广播消息给房间内所有用户
    emit('receive_message', {
        'username': username,
        'content': message,
        'type': 'user'
    }, room=room)
    print(f"消息已广播到房间: {room}")

@socketio.on('join')
def handle_join(data):
    """处理用户加入房间事件"""
    # 从online_users字典中获取用户名
    if request.sid not in online_users:
        return
    
    username = online_users[request.sid]['username']
    new_room = data['room']
    
    # 如果用户已经在房间中，先离开
    leave_room(online_users[request.sid]['room'])
    
    # 加入新房间
    join_room(new_room)
    online_users[request.sid]['room'] = new_room
    
    emit('joined', {'room': new_room}, room=request.sid)
    emit('receive_message', {
        'content': f'{username} 加入了房间',
        'type': 'system'
    }, room=new_room)

if __name__ == '__main__':
    print(f"[DEBUG] 启动服务器...")
    print(f"[DEBUG] 配置: DEBUG={config.DEBUG}, SECRET_KEY={config.SECRET_KEY[:5]}...")
    print(f"[DEBUG] SocketIO异步模式: {socketio.async_mode}")
    
    try:
        # 使用非调试模式启动，提高稳定性
        socketio.run(app, host='0.0.0.0', port=12345, debug=False, use_reloader=False)
        print(f"[DEBUG] 服务器正常关闭")
    except Exception as e:
        print(f"[ERROR] 服务器启动失败: {e}")
        import traceback
        traceback.print_exc()
