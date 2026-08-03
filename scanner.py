import socket
import argparse
import concurrent.futures
from datetime import datetime
import sys

def get_banner(s): #嘗試抓取服務的 Banner (服務橫幅)
    try:
        # 接收最多 1024 bytes 的資料，並設定極短的 timeout 避免卡住
        s.settimeout(1.0)
        return s.recv(1024).decode('utf-8', errors='ignore').strip()
    except:
        return ""

def scan_port(ip, port): #單一通訊埠掃描與 Banner 抓取邏輯
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        
        result = s.connect_ex((ip, port))
        if result == 0:
            banner = get_banner(s)
            if banner: #把換行符號拿掉避免印出來版面亂掉
                banner_clean = banner.replace('\n', ' ').replace('\r', '')
                print(f"[+] Port {port:5} 開啟 (Open) | 服務: {banner_clean[:40]}")
            else:
                print(f"[+] Port {port:5} 開啟 (Open)")
        s.close()
    except Exception:
        pass

def main(): # 設定 argparse 來接收終端機指令
    parser = argparse.ArgumentParser(description="簡易多執行緒通訊埠掃描器 (Simple Port Scanner)")
    parser.add_argument("-t", "--target", required=True, help="要掃描的目標 IP 地址 (例如: 127.0.0.1)")
    parser.add_argument("-p", "--ports", default="1-1024", help="掃描的通訊埠範圍，預設為 1-1024 (例如: 20-80)")
    
    args = parser.parse_args()
    target_ip = args.target
    
    try:
        start_port, end_port = map(int, args.ports.split('-'))
    except ValueError:
        print("[-] 通訊埠範圍格式錯誤！請使用 '開始-結束' 的格式，例如: 1-1024")
        sys.exit(1)

    print("-" * 60)
    print(f"[*] 掃描目標: {target_ip}")
    print(f"[*] 掃描範圍: Port {start_port} 到 {end_port}")
    print(f"[*] 開始時間: {datetime.now()}")
    print("-" * 60)

    # 使用 ThreadPoolExecutor 實現多執行緒併發掃描
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        futures = []
        for port in range(start_port, end_port + 1):
            futures.append(executor.submit(scan_port, target_ip, port))
            
    print("-" * 60)
    print(f"[*] 掃描完成！結束時間: {datetime.now()}")

if __name__ == "__main__":
    main()