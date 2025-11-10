#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import time
import pyperclip
import keyboard
from pywinauto import Application

# 1. 启动微信（若已启动可跳过）
try:
    app = Application(backend="uia").start("C:\\Program Files (x86)\\Tencent\\WeChat\\WeChat.exe")
except:
    print("微信可能已在运行")

# 2. 等待微信启动
time.sleep(5)

# 3. 激活微信主窗口
app = Application(backend="uia").connect(title_re="微信")
main_win = app.window(title_re="微信")
main_win.set_focus()

# 4. 打开目标聊天（使用 Ctrl+F 搜索联系人）
keyboard.press_and_release('ctrl+f')
time.sleep(0.5)

target_name = "文件传输助手"  # 你的联系人或群名
pyperclip.copy(target_name)
keyboard.press_and_release('ctrl+v')
time.sleep(1)
keyboard.press_and_release('enter')

# 5. 输入并发送消息
message = "你好，这是自动发送的信息 😊"
pyperclip.copy(message)
time.sleep(0.5)
keyboard.press_and_release('ctrl+v')
time.sleep(0.5)
keyboard.press_and_release('enter')

print("消息已发送！")
