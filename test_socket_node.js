// Node.js Socket.IO 测试脚本
const { io } = require('socket.io-client');

// 创建Socket.IO客户端，只使用轮询方式
const socket = io('http://127.0.0.1:12345', {
  transports: ['polling'],
  upgrade: false,
  timeout: 30000,
  reconnection: true,
  reconnectionAttempts: 5,
  reconnectionDelay: 1000
});

// 事件处理

// 连接成功
socket.on('connect', () => {
  console.log('✅ Socket.IO连接成功！');
  console.log('连接ID:', socket.id);
  
  // 模拟用户登录
  socket.emit('login', { username: 'TestUser' });
  
  // 测试发送消息
  setTimeout(() => {
    console.log('\n📤 发送测试消息...');
    socket.emit('message', { content: '@成小理 你好，测试AI回复' });
  }, 1000);
});

// 接收普通消息
socket.on('message', (data) => {
  console.log('\n📥 收到消息:', data);
});

// AI回复开始
socket.on('ai_response_start', () => {
  console.log('\n🤖 AI回复开始...');
});

// AI回复内容
socket.on('ai_response_chunk', (data) => {
  process.stdout.write(data.content);
});

// AI回复结束
socket.on('ai_response_end', () => {
  console.log('\n\n✅ AI回复结束');
  
  // 1秒后断开连接
  setTimeout(() => {
    socket.disconnect();
  }, 1000);
});

// 用户列表更新
socket.on('update_user_list', (users) => {
  console.log('\n👥 用户列表更新:', users);
});

// 连接错误
socket.on('connect_error', (error) => {
  console.error('❌ Socket.IO连接错误:', error.message);
});

// 断开连接
socket.on('disconnect', () => {
  console.log('\n👋 Socket.IO连接已断开');
  process.exit(0);
});

// 5秒后如果没有连接成功则退出
setTimeout(() => {
  if (!socket.connected) {
    console.error('❌ 连接超时');
    process.exit(1);
  }
}, 5000);
