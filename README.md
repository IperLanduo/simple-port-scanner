# Simple Port Scanner (簡易通訊埠掃描器)

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

這是一個使用 Python 撰寫的基礎 TCP 通訊埠掃描器，為資安學習過程中的實作專案。

## 功能
- **多執行緒掃描:** 提升掃描速度
- **命令列引數支援:** 使用 argparse 處理輸入
- **服務辨識:** 嘗試抓取開放服務的回應橫幅，辨識背後運作的軟體
- **自訂範圍:** 可自由指定掃描的通訊埠範圍

## 使用方式
1. 確保已安裝 Python 3。
2. 執行程式：`python scanner.py`
3. 依照提示輸入目標 IP 即可開始掃描。

## ⚠️ 安全警告 (Disclaimer)
本專案僅供學術研究與授權測試使用。未經擁有者明確授權，**絕對禁止**使用此工具掃描任何外部伺服器或網站。
