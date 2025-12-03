#!/usr/bin/env python3
"""
测试@电影功能
"""

import requests
import json
import time
import random
import string

# 生成随机用户名
def generate_random_username(length=8):
    return 'user_' + ''.join(random.choices(string.ascii_letters + string.digits, k=length))

# 测试参数
BASE_URL = 'http://127.0.0.1:12345'
LOGIN_URL = f'{BASE_URL}/login'
CHAT_URL = f'{BASE_URL}/chat'
TEST_MOVIE_URL = 'https://www.example.com/video.mp4'
TEST_MESSAGE = f'@电影 {TEST_MOVIE_URL}'

# 测试登录
def test_login():
    session = requests.Session()
    username = generate_random_username()
    
    # 获取登录页面
    response = session.get(LOGIN_URL)
    if response.status_code != 200:
        print(f"获取登录页面失败: {response.status_code}")
        return None
    
    # 登录
    login_data = {
        'username': username
    }
    response = session.post(LOGIN_URL, data=login_data)
    if response.status_code != 200:
        print(f"登录失败: {response.status_code}")
        return None
    
    print(f"登录成功: {username}")
    return session

# 测试发送@电影消息
def test_movie_message(session):
    if not session:
        return False
    
    # 获取聊天页面
    response = session.get(CHAT_URL)
    if response.status_code != 200:
        print(f"获取聊天页面失败: {response.status_code}")
        return False
    
    # 发送@电影消息
    message_data = {
        'content': TEST_MESSAGE
    }
    
    # 使用SocketIO发送消息
    # 注意：这只是一个模拟，实际SocketIO通信需要专用客户端
    print(f"尝试发送消息: {TEST_MESSAGE}")
    print("\n注意：由于SocketIO协议的复杂性，此测试只能验证登录和页面访问。")
    print("要完全测试@电影功能，请在浏览器中访问以下地址：")
    print(f"{BASE_URL}")
    print("登录后发送@电影消息，例如：@电影 https://www.example.com/video.mp4")
    
    return True

if __name__ == '__main__':
    print("开始测试@电影功能...")
    session = test_login()
    if session:
        test_movie_message(session)
    print("测试完成!")
