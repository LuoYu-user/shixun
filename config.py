# OODaiP聊天室配置文件

# WebSocket服务器地址配置
SERVERS = {
    'local': 'ws://localhost:12345',
    'server1': 'ws://server1.example.com:12345',
    'server2': 'ws://server2.example.com:12345',
    'test': 'ws://test.example.com:12345',
    'public': 'http://ytsqtr81zc53.ngrok.xiaomiqiu123.top'  # 公网地址，替换为您的实际公网IP
}

# 固定密码
FIXED_PASSWORD = '123456'

# 应用配置
DEBUG = True
SECRET_KEY = 'your-secret-key-here'  # 生产环境中应替换为随机密钥