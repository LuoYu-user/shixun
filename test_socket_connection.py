import socketio
import time
import json

# 创建Socket.IO客户端
print("正在创建Socket.IO客户端...")
sio = socketio.Client()

# 连接事件
@sio.event
def connect():
    print("Socket.IO连接成功！")
    print(f"当前连接ID: {sio.sid}")
    print(f"使用的传输方式: {sio.transport()}")
    
    # 发送测试消息
    sio.emit('send_message', {'content': '测试消息'})

@sio.event
def connect_error(e):
    print(f"连接错误: {e}")

@sio.event
def disconnect():
    print("连接断开！")

# 接收消息事件
@sio.on('receive_message')
def on_message(data):
    print(f"收到消息: {json.dumps(data, ensure_ascii=False)}")

# 用户列表更新事件
@sio.on('update_users')
def on_update_users(users):
    print(f"在线用户列表: {users}")

# 尝试连接
print("正在连接到服务器...")
try:
    sio.connect('http://127.0.0.1:12345', transports=['polling'])
    
    # 保持连接一段时间
    time.sleep(5)
    
    # 断开连接
    sio.disconnect()
    print("测试完成！")
except Exception as e:
    print(f"连接失败: {e}")
    import traceback
    traceback.print_exc()
