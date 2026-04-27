@echo off
chcp 65001 >nul
echo ==========================================
echo   A股新手入门系统教程 - GitHub部署工具
echo ==========================================
echo.

REM Check if git is available
git --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到Git，请先安装Git
    echo 下载地址：https://git-scm.com/download/win
    pause
    exit /b 1
)

echo 步骤1/4: 检查Git配置...
git config --global user.name >nul 2>&1
if errorlevel 1 (
    echo 请输入您的Git用户名：
    set /p GIT_USER=
    git config --global user.name "%GIT_USER%"
)

git config --global user.email >nul 2>&1
if errorlevel 1 (
    echo 请输入您的Git邮箱：
    set /p GIT_EMAIL=
    git config --global user.email "%GIT_EMAIL%"
)

echo.
echo 步骤2/4: 配置远程仓库...
echo.
echo 请先在GitHub上创建一个新仓库：
echo   1. 访问 https://github.com/new
echo   2. 输入仓库名称（如：agu-beginner-tutorial）
echo   3. 选择公开或私有
echo   4. 点击 "Create repository"
echo.
echo 创建完成后，请输入您的GitHub仓库地址：
echo 格式：https://github.com/用户名/仓库名.git
echo 或：git@github.com:用户名/仓库名.git
set /p REPO_URL=

echo.
echo 步骤3/4: 添加远程仓库并推送...
git remote add origin %REPO_URL% 2>nul
if errorlevel 1 (
    git remote set-url origin %REPO_URL%
)

echo 正在推送到GitHub...
git push -u origin master

if errorlevel 1 (
    echo.
    echo 推送失败，尝试使用main分支...
    git branch -M main
    git push -u origin main
)

echo.
echo 步骤4/4: 验证部署...
git remote -v

echo.
echo ==========================================
echo   部署完成！
echo ==========================================
echo.
echo 您的项目已推送到：%REPO_URL%
echo.
echo 您可以通过以下方式访问：
echo   - 代码仓库：%REPO_URL%
echo   - 网页版：%REPO_URL%/blob/main/index.html
echo.
echo 提示：如果推送失败，请检查：
echo   1. GitHub仓库是否已创建
echo   2. 仓库地址是否正确
echo   3. 是否有推送权限（私有仓库需要认证）
echo.
pause
