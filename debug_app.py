import traceback
import sys

try:
    from app import app, socketio
    print("导入成功")
    print(f"应用配置: {app.config}")
    
    # 尝试运行应用
    socketio.run(app, host='127.0.0.1', port=8080, debug=True)
except Exception as e:
    print(f"错误类型: {type(e).__name__}")
    print(f"错误信息: {e}")
    print("\n堆栈跟踪:")
    traceback.print_exc()
    sys.exit(1)