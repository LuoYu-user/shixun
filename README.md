# OODaiP聊天室

## 项目简介
OODaiP聊天室是一个基于Flask和Socket.IO开发的实时聊天应用，支持用户在线聊天、@机器人功能和视频嵌入功能。

## 功能特性

### 核心功能
- ✅ 实时聊天功能
- ✅ 用户在线状态显示
- ✅ 消息历史记录
- ✅ 支持@机器人进行对话
- ✅ @电影功能，支持视频嵌入播放

### 技术特点
- Flask + Socket.IO构建实时通信
- 响应式前端设计
- 支持轮询通信模式（禁用WebSocket以提高兼容性）
- 支持AI对话功能
- 支持视频内容嵌入

## 技术栈

### 后端
- Python 3.10+
- Flask 2.0+
- Flask-SocketIO
- OpenAI API（SiliconFlow AI API）

### 前端
- HTML5
- CSS3
- JavaScript
- Socket.IO Client

## 项目结构

```
xiaoyeChat/
├── app.py              # 主应用程序入口
├── config.py           # 配置文件
├── debug_app.py        # 调试应用程序
├── test_app.py         # 测试脚本
├── test_movie_feature.py  # @电影功能测试脚本
├── templates/          # HTML模板
│   ├── login.html      # 登录页面
│   ├── chat.html       # 聊天页面
│   └── test_socket.html  # Socket测试页面
├── static/             # 静态资源
│   ├── css/            # CSS样式文件
│   ├── images/         # 图片资源
│   └── js/             # JavaScript文件
├── design/             # 设计文件
└── venv/               # 虚拟环境
```

## 环境配置

### 1. 安装Python
确保您的系统已安装Python 3.10或更高版本。

### 2. 创建虚拟环境
```bash
# Windows
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. 安装依赖
```bash
pip install flask flask-socketio openai
```

## 配置说明

### 主要配置文件
配置文件位于 `config.py`，包含以下关键配置项：

```python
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
```

### AI API配置
在 `app.py` 中配置AI API相关信息：

```python
# 配置SiliconFlow AI API
AI_API_KEY = "sk-ttthhuumalnhthkgyciiggbgnohtjdbojklbzevypjgzgszf"
AI_MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
AI_API_BASE = "https://api.siliconflow.cn/v1/"
```

## 启动方法

### 开发环境启动

```bash
# 激活虚拟环境
venv\Scripts\activate

# 启动服务器
python app.py
```

服务器将在 `http://localhost:12345` 启动。

### 生产环境启动

```bash
# 使用生产级WSGI服务器（如Gunicorn）
gunicorn -k eventlet -w 1 app:app -b 0.0.0.0:12345
```

## 功能使用

### 登录
1. 访问 `http://localhost:12345/login`
2. 输入用户名（无需密码，直接登录）
3. 点击登录按钮进入聊天界面

### 聊天
1. 在输入框中输入消息
2. 点击发送按钮或按Enter键发送消息

### @机器人功能
1. 在输入框中输入 `@成小理 你的问题`
2. 机器人将自动回复

### @电影功能
1. 在输入框中输入 `@电影 视频URL`
2. 系统将自动解析视频并在聊天界面中显示视频播放器

**使用示例：**
```
@电影 https://www.example.com/video.mp4
```

视频将以400x400像素的iframe形式嵌入到聊天界面中。

## Socket.IO配置说明

为了提高兼容性，当前配置禁用了WebSocket，仅使用轮询模式：

```python
socketio = SocketIO(app, 
                   cors_allowed_origins='*', 
                   transports=['polling'], 
                   async_mode='threading', 
                   allow_upgrades=False, 
                   ping_timeout=60, 
                   ping_interval=25, 
                   http_compression=False, 
                   websocket=False)
```

如果需要启用WebSocket，只需修改上述配置即可。

## 开发指南

### 主要功能模块

#### 1. 用户认证
```python
@app.route('/login', methods=['GET', 'POST'])
def login():
    # 登录逻辑
```

#### 2. 消息处理
```python
@socketio.on('message')
def handle_message(message_data):
    # 消息处理逻辑
```

#### 3. AI响应处理
```python
# AI API调用和流式响应处理
```

#### 4. 视频嵌入功能
```javascript
// 前端@电影消息处理逻辑
```

### 代码扩展建议

1. **添加用户注册功能**
2. **实现私聊功能**
3. **添加文件上传功能**
4. **实现消息加密功能**
5. **添加更多媒体类型支持**
6. **实现消息撤回功能**

## 测试

项目包含多个测试脚本：

```bash
# 运行测试脚本
python test_app.py

# 测试@电影功能
python test_movie_feature.py
```

## 注意事项

1. **AI API密钥安全**：生产环境中应使用环境变量或密钥管理服务存储API密钥
2. **跨域配置**：当前配置允许所有跨域请求，生产环境中应限制允许的域名
3. **性能优化**：消息历史记录应限制数量，避免内存占用过大
4. **安全性**：生产环境中应启用HTTPS，避免明文传输
5. **密码配置**：生产环境中应修改默认密码和密钥

## 版本历史

### v1.0.0
- 初始版本发布
- 实现基本聊天功能
- 实现@机器人功能
- 实现@电影功能

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过以下方式联系：

- 项目地址：[GitHub Repository]
- 邮箱：[your-email@example.com]

---

**最后更新时间：** 2025-12-03
**开发者：** OODaiP Team
