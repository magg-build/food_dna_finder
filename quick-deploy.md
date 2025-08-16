# 🚀 快速部署指南 - 5分钟上线

## 📱 Railway 一键部署（推荐）

### 步骤1: 准备代码
```bash
# 确保所有文件都在项目目录中
ls -la
# 应该看到: app.py, requirements.txt, Procfile, *.html
```

### 步骤2: 上传到GitHub
1. 在GitHub创建新仓库
2. 上传所有项目文件

### 步骤3: Railway部署
1. 访问 [Railway.app](https://railway.app)
2. 用GitHub账号登录
3. 点击 "New Project" → "Deploy from GitHub repo"
4. 选择您的仓库
5. 等待自动部署（约2-3分钟）

### 步骤4: 获取链接
- Railway会提供一个 `.railway.app` 域名
- 点击即可分享给用户测试

## 🎯 部署后测试清单

访问您的部署链接，测试以下功能：

- [ ] 首页加载正常
- [ ] DNA分析页面可用
- [ ] 食材选择功能正常
- [ ] 菜单生成功能正常
- [ ] 移动端显示正常

## 🔗 示例链接
部署完成后，您会得到类似这样的链接：
```
https://food-dna-production.railway.app
```

## 💡 常见问题

**Q: 部署失败？**
A: 检查 `requirements.txt` 和 `Procfile` 是否存在

**Q: 页面空白？**
A: 查看Railway日志，通常是端口配置问题

**Q: API不工作？**
A: 确认 `app.py` 中的CORS设置

**Q: 如何更新？**
A: 直接推送代码到GitHub，Railway会自动重新部署

## 🚨 紧急备选方案

如果Railway有问题，可以快速切换到：

### Render.com
1. 访问 [render.com](https://render.com)
2. 连接GitHub仓库
3. 使用 `render.yaml` 配置

### Vercel（静态部署）
```bash
npm i -g vercel
vercel
```

---

**💫 预计用时: 5分钟获得可分享链接！**
