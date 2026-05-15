# GitHub 上传步骤（中文说明）

这个文件夹已经是一个脱敏后的 GitHub 项目版本，可以直接上传。请不要把原始题目 PDF、原始 snapshot/trade CSV、提交版 HTML、公司名称或完整笔试答案上传到 GitHub。

## 1. 下载并解压项目

下载压缩包：

```text
high-frequency-market-data-analytics.zip
```

解压后，你会看到这个文件夹：

```text
high-frequency-market-data-analytics/
```

## 2. 在 GitHub 创建新仓库

打开 GitHub，点击右上角 `+`，选择 `New repository`。

Repository name 填：

```text
high-frequency-market-data-analytics
```

建议一开始选择 `Private`，检查无误后再改成 `Public`。

不要勾选自动创建 README，因为这个项目文件夹里已经有 README.md。

## 3. 在电脑 Terminal 进入项目文件夹

假设你把项目解压到了 Downloads 文件夹，运行：

```bash
cd ~/Downloads/high-frequency-market-data-analytics
```

如果你放在 Desktop，就运行：

```bash
cd ~/Desktop/high-frequency-market-data-analytics
```

## 4. 初始化 Git 并提交

```bash
git init
git add .
git commit -m "Initial commit: high-frequency market data analytics project"
```

## 5. 连接 GitHub 仓库并上传

把 `YOUR_USERNAME` 换成你的 GitHub 用户名：

```bash
git remote add origin https://github.com/YOUR_USERNAME/high-frequency-market-data-analytics.git
git branch -M main
git push -u origin main
```

如果 GitHub 网页给了你自己的 repository URL，就用网页上的 URL 替换上面的链接。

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
