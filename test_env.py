# 测试环境脚本
import sys
print(f"Python版本: {sys.version}")

try:
    import flask
    print("Flask已安装")
except ImportError:
    print("Flask未安装")

try:
    import flask_socketio
    print("Flask-SocketIO已安装")
except ImportError:
    print("Flask-SocketIO未安装")

try:
    import gevent
    print("Gevent已安装")
except ImportError:
    print("Gevent未安装")

try:
    import geventwebsocket
    print("Gevent-WebSocket已安装")
except ImportError:
    print("Gevent-WebSocket未安装")
