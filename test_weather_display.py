import socketio
import time
import json

# 创建客户端
sio = socketio.Client()

connected = False
room_joined = False

sio.on('connect', lambda: print('已连接到服务器'))
sio.on('disconnect', lambda: print('已从服务器断开连接'))

sio.on('receive_message', lambda data: print(f'收到消息: {data}'))

sio.on('receive_weather', lambda data: {
    print(f'收到天气消息: {data}'),
    print(f'天气信息: {data.get("weather_info")}')
})

sio.on('update_users', lambda users: print(f'在线用户: {users}'))

try:
    # 连接到服务器
    sio.connect('http://localhost:12345', transports=['polling'])
    connected = True
    
    # 等待连接建立
    time.sleep(1)
    
    # 加入房间
    sio.emit('join', {
        'username': '测试用户',
        'room': 'test_room'
    })
    room_joined = True
    
    # 等待加入房间
    time.sleep(1)
    
    # 发送天气查询
    sio.emit('send_message', {
        'content': '@天气 北京',
        'room': 'test_room'
    })
    
    # 等待响应
    time.sleep(5)
    
except Exception as e:
    print(f'发生错误: {e}')
    import traceback
    traceback.print_exc()
finally:
    if connected:
        sio.disconnect()
