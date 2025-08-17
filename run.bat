@echo off
setlocal enabledelayedexpansion

:: 检查是否安装了 python
python --version >nul 2>&1
if errorlevel 1 (
    echo Python 未安装或未正确配置环境，请先安装Python3.10以上版本。
    echo 安装Python 的第一个页面必须勾选Add python.exe to PATH.
    pause
    exit /b
)

:: 获取 Python 版本
for /f "tokens=2 delims= " %%i in ('python --version') do set ver=%%i

:: 分离主版本号和次版本号
for /f "tokens=1-3 delims=." %%a in ("!ver!") do (
    set major=%%a
    set minor=%%b
)

:: 判断版本是否 >= 3.10
set /a cmp=!major!*100 + !minor!
if !cmp! GEQ 310 (
    echo Python 版本符合要求：!ver!
    :: 在此添加后续命令，例如：
    :: pip install -r requirements.txt
    :: python xhs.py
	echo 正在安装依赖库...
	pip install -U -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

	if %errorlevel% neq 0 (
		echo 安装依赖失败，请检查 requirements.txt 文件或 pip 环境。
		pause
		exit /b %errorlevel%
	)

	echo 正在运行 xhs.py 脚本...
	python xhs.py
) else (
    echo Python 版本过低：!ver!，需要 >= 3.10
	pause
)
   
exit /b
