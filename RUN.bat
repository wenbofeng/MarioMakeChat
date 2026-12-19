@echo off
chcp 65001 >nul
title 墨墨 AI 启动器 - V10.3.0
color 0B

echo ==========================================
echo    🎂 MarioMakeChat V10.3.0 启动器
echo ==========================================

:: 1. 清理 5001 端口
echo.
echo 🧹 正在检查并清理 5001 端口...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5001') do (
    taskkill /F /PID %%a >nul 2>&1
)
echo 端口清理完毕。

:: 2. 启动服务
echo.
echo 🚀 正在启动墨墨 AI 后端...
start /B python server.py

:: 3. 等待 3 秒后打开浏览器
echo.
echo ⏳ 等待服务器就绪...
timeout /t 3 /nobreak >nul
echo ✅ 启动成功，正在打开浏览器...
start http://127.0.0.1:5001

echo.
echo 提示：请勿关闭此黑窗口，关闭窗口即停止墨墨服务。
echo.
pause