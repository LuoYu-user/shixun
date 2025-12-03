# SocketIO集成测试：测试天气功能的完整流程
import socketio
import time
import threading

# 创建SocketIO客户端实例
sio = socketio.Client()

# 连接事件
@sio.event
def connect():
    print('成功连接到服务器！')
    # 连接后加入房间
    sio.emit('join', {'room': 'test'})

# 接收消息事件
@sio.event
def receive_message(data):
    print(f'收到普通消息: {data}')

# 接收天气消息事件
@sio.event
def receive_weather(data):
    print(f'收到天气消息: {data}')
    if data and data.get('weather_info'):
        print(f'天气信息: {data["weather_info"]}')
        print(f'城市: {data["weather_info"].get("city")}')
        print(f'温度: {data["weather_info"].get("temp")}°C')
        print(f'天气: {data["weather_info"].get("weather")}')
        print('天气卡片应该已经弹出了！')
    else:
        print('天气信息不完整')

# 接收音乐消息事件
@sio.event
def receive_music(data):
    print(f'收到音乐消息: {data}')

# 断开连接事件
@sio.event
def disconnect():
    print('与服务器断开连接！')

def test_weather_feature():
    try:
        # 连接服务器
        print('正在连接到服务器...')
        sio.connect('http://localhost:12345', transports=['polling'])
        
        # 等待连接建立
        time.sleep(1)
        
        # 发送天气指令
        print('\n发送天气指令 "@天气 北京"...')
        sio.emit('send_message', {'content': '@天气 北京'})
        
        # 等待接收天气消息
        print('等待接收天气消息...')
        time.sleep(5)
        
        # 发送另一个天气指令
        print('\n发送天气指令 "@天气 上海"...')
        sio.emit('send_message', {'content': '@天气 上海'})
        
        # 等待接收天气消息
        print('等待接收天气消息...')
        time.sleep(5)
        
        # 断开连接
        sio.disconnect()
        print('\n测试完成！')
        
    except Exception as e:
        print(f'测试过程中发生错误: {e}')
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_weather_feature()
