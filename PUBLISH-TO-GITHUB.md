# 发布到 GitHub

当前项目已完成为一个可发布的仓库。请先安装 Git 并登录 GitHub，然后在本目录执行：

```bash
git init
git add .
git commit -m "feat: add smart manufacturing AI portfolio"
git branch -M main
git remote add origin https://github.com/<你的用户名>/smart-manufacturing-ai-portfolio.git
git push -u origin main
```

在 GitHub 网页端新建仓库时：

- 仓库名：`smart-manufacturing-ai-portfolio`
- 描述：`AI portfolio for smart manufacturing: predictive maintenance, visual inspection and industrial knowledge assistant.`
- 选择 Public
- 不要勾选自动创建 README、`.gitignore` 或 License（本地已有文件）

推送完成后，把仓库网址放入你的简历和招聘平台个人主页。
