import socket
import sys
from datetime import datetime

# 1. 取得使用者輸入的目標
target = input("請輸入要掃描的目標 IP (預設建議測試 127.0.0.1): ")

print("-" * 50)
print(f"正在掃描目標: {target}")
print(f"掃描開始時間: {datetime.now()}")
print("-" * 50)

try:
    # 2. 設定掃描範圍 (這裡示範掃描常見的 1 到 1024 埠)
    for port in range(1, 1025):
        # 建立一個 IPv4 (AF_INET) 與 TCP (SOCK_STREAM) 的 Socket 物件
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # 設定超時時間為 0.5 秒，避免遇到關閉的 Port 程式卡住太久
        socket.setdefaulttimeout(0.5) 
        
        # 3. 嘗試連線。connect_ex 成功會回傳 0，失敗會回傳錯誤碼
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"[+] Port {port} 是開啟的 (Open)")
        
        # 關閉連線，釋放資源
        s.close()

# 4. 加入防呆機制
except KeyboardInterrupt:
    print("\n掃描已由使用者強制中斷。")
    sys.exit()
except socket.gaierror:
    print("\n無法解析該主機名稱。")
    sys.exit()
except socket.error:
    print("\n無法連線到伺服器。")
    sys.exit()