# GitHub 上传步骤（中文说明）

这个文件夹是一个脱敏后的 GitHub portfolio project。请不要把原始题目 PDF、原始 snapshot/trade CSV、提交版 HTML、公司名称、Recruiter 名字或完整笔试答案上传到 GitHub。

## 1. 在 GitHub 创建新仓库

打开 GitHub，点击右上角 `+`，选择 `New repository`。

Repository name 填：

```text
high-frequency-market-data-analytics
```

建议先选择 `Private`，检查无误后再改成 `Public`。

不要勾选自动创建 README，因为项目里已经包含 `README.md`。

## 2. 在 Terminal 进入项目文件夹

如果你把项目放在 Downloads：

```bash
cd ~/Downloads/high-frequency-market-data-analytics
```

如果你把项目放在 Desktop：

```bash
cd ~/Desktop/high-frequency-market-data-analytics
```

## 3. 初始化 Git 并提交

```bash
git init
git add .
git commit -m "Initial commit: high-frequency market data analytics project"
```

## 4. 连接 GitHub 仓库并上传

把 `YOUR_USERNAME` 换成你的 GitHub 用户名：

```bash
git remote add origin https://github.com/YOUR_USERNAME/high-frequency-market-data-analytics.git
git branch -M main
git push -u origin main
```

如果已经添加过 origin，使用：

```bash
git remote set-url origin https://github.com/YOUR_USERNAME/high-frequency-market-data-analytics.git
```

## 5. 如果 GitHub 要求输入密码

GitHub 现在不支持用账号密码 push。Password 位置需要粘贴 Personal Access Token。

路径：

```text
GitHub → Settings → Developer settings → Personal access tokens
```

生成 token 后，在 Terminal 里：

```text
Username: 你的 GitHub 用户名
Password: 粘贴 token，不是 GitHub 登录密码
```

Terminal 粘贴 token 时不显示字符是正常的。

## 6. 上传前检查

确认项目里没有以下内容：

```text
原始 CSV 数据
原始题目 PDF
提交版 HTML
公司名称
Recruiter 名字
完整题目截图
完整原题答案
```

这个版本只包含通用代码、README、脱敏 notebook、synthetic demo 和图表，适合作为 portfolio project 展示。
