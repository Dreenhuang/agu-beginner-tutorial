# GitHub部署指南

## 快速部署步骤

### 方法一：使用自动部署脚本（推荐）

1. **确保已安装Git**
   - 下载地址：https://git-scm.com/download/win
   - 安装时保持默认选项即可

2. **运行部署脚本**
   - 双击运行 `deploy_to_github.bat`
   - 按提示输入GitHub仓库地址
   - 脚本会自动完成推送

### 方法二：手动部署

#### 第1步：创建GitHub仓库

1. 访问 https://github.com/new
2. 输入仓库名称，例如：`agu-beginner-tutorial`
3. 选择 **Public**（公开）或 **Private**（私有）
4. 不要勾选 "Initialize this repository with a README"
5. 点击 **Create repository**

#### 第2步：配置本地Git（如未配置）

```bash
git config --global user.name "您的用户名"
git config --global user.email "您的邮箱@example.com"
```

#### 第3步：添加远程仓库并推送

在项目目录下打开命令行，执行：

```bash
# 添加远程仓库（替换为您的仓库地址）
git remote add origin https://github.com/您的用户名/仓库名.git

# 推送到GitHub
git push -u origin master
```

如果推送失败，尝试：

```bash
# 切换到main分支再推送
git branch -M main
git push -u origin main
```

#### 第4步：验证部署

访问 `https://github.com/您的用户名/仓库名` 查看代码是否已成功推送。

## 启用GitHub Pages（可选）

如果想通过网页直接访问教程，可以启用GitHub Pages：

1. 进入GitHub仓库页面
2. 点击 **Settings**（设置）
3. 左侧菜单选择 **Pages**
4. **Source** 选择 **Deploy from a branch**
5. **Branch** 选择 **master** 或 **main**，文件夹选择 **/(root)**
6. 点击 **Save**
7. 等待几分钟后，访问 `https://您的用户名.github.io/仓库名/` 即可查看

## 常见问题

### Q: 推送时提示需要认证
A: 
- **HTTPS方式**：输入GitHub用户名和密码（或Personal Access Token）
- **SSH方式**：需要先配置SSH密钥，参考 https://docs.github.com/cn/authentication/connecting-to-github-with-ssh

### Q: 提示 "failed to push some refs"
A: 可能是远程仓库有更新，先执行 `git pull origin master` 再推送

### Q: 如何更新已部署的内容？
A: 修改文件后执行：
```bash
git add -A
git commit -m "更新说明"
git push origin master
```

## 项目文件说明

部署到GitHub后，仓库将包含以下文件：

| 文件/目录 | 说明 |
|-----------|------|
| `README.md` | 项目说明文档 |
| `index.html` | 网页版入口 |
| `A股新手入门系统教程-完整版.md` | Markdown完整版 |
| `A股新手入门系统教程-完整版.docx` | Word完整版 |
| `chapters/` | 各章节Markdown源文件 |
| `html/` | 各章节HTML网页文件 |
| `教程大纲.md` | 教程内容大纲 |

## 联系方式

如有部署问题，请检查GitHub官方文档：
- https://docs.github.com/cn/get-started
