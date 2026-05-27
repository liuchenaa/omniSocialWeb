@echo off
chcp 65001 >nul
title OmniSocial
cd /d "%~dp0"

echo ==================================
echo   OmniSocial v2.0
echo ==================================

:: 查找 Python：优先同目录便携版，否则用系统 PATH
set PYTHON=
if exist "%~dp0python\python.exe" set PYTHON=%~dp0python\python.exe
if "%PYTHON%"=="" set PYTHON=python

"%PYTHON%" --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] 找不到 Python，请安装后重试
    echo 下载: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Python: %PYTHON%
echo.

:: 安装依赖
if not exist "backend\.deps_installed" (
    echo [1/2] 安装依赖...
    "%PYTHON%" -m pip install -r backend\requirements.txt -q
    if errorlevel 1 (
        echo [ERROR] 安装失败，请检查网络后删除 backend\.deps_installed 重试
        pause
        exit /b 1
    )
    echo. > backend\.deps_installed
    echo [OK] 依赖安装完成
)

:: 启动
echo [2/2] 启动服务器...
echo 浏览器将打开 http://127.0.0.1:8000
echo 关闭此窗口即可停止服务
echo.
start "" http://127.0.0.1:8000
cd backend
"%PYTHON%" -m uvicorn app.main:app --host 0.0.0.0 --port 8000
pause
