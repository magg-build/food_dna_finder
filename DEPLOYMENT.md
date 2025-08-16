# 🚀 饮食DNA美食家 - 线上部署指南

## 📋 部署选项

### 1. Railway 部署（推荐）⭐
Railway 是最简单的部署方式，支持自动构建和免费额度。

#### 步骤：
1. 注册 [Railway](https://railway.app/) 账号
2. 连接 GitHub 仓库（推荐）或直接上传代码
3. Railway 会自动检测项目并部署
4. 获得可分享的域名链接

#### 优势：
- ✅ 免费额度充足
- ✅ 自动 HTTPS
- ✅ 自动构建部署
- ✅ 支持自定义域名

### 2. Render 部署
Render 提供现代化的部署体验。

#### 步骤：
1. 注册 [Render](https://render.com/) 账号
2. 创建新的 Web Service
3. 连接 GitHub 仓库
4. 配置构建命令：`pip install -r requirements.txt`
5. 配置启动命令：`python app.py`

### 3. Heroku 部署
经典的云平台选择。

#### 步骤：
1. 注册 [Heroku](https://heroku.com/) 账号
2. 安装 Heroku CLI
3. 在项目目录运行：
```bash
heroku create your-app-name
git push heroku main
```

### 4. Vercel 部署
适合静态站点和 Serverless 应用。

#### 步骤：
1. 注册 [Vercel](https://vercel.com/) 账号
2. 安装 Vercel CLI：`npm i -g vercel`
3. 在项目目录运行：`vercel`

## 📁 项目文件说明

```
饮食DNA美食家/
├── app.py                     # Flask 应用主文件
├── requirements.txt           # Python 依赖
├── Procfile                  # 部署配置（Heroku/Railway）
├── runtime.txt               # Python 版本指定
├── index.html                # 首页
├── dna-analysis.html         # DNA 分析页面
├── ingredient-expansion.html # 食材拓展页面
├── menu-thinking.html        # 菜单思考页面
├── recipes_database.json     # 菜谱数据库
└── DEPLOYMENT.md             # 本部署文档
```

## 🔧 环境变量配置

在部署平台设置以下环境变量：

```bash
FLASK_ENV=production          # 生产环境标识
PORT=5000                     # 端口号（平台会自动设置）
```

## 🌐 快速部署按钮

### Railway 一键部署
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template?template=https://github.com/your-username/your-repo)

### Render 一键部署
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

### Heroku 一键部署
[![Deploy to Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy)

## 📱 测试部署

部署完成后，访问生成的域名测试以下功能：

1. ✅ 首页加载
2. ✅ DNA 分析流程
3. ✅ 食材选择功能
4. ✅ 菜单生成功能
5. ✅ API 接口响应

测试链接示例：
- 主页: `https://your-app.railway.app/`
- 健康检查: `https://your-app.railway.app/api/health`

## 🚨 常见问题

### Q: 部署失败？
A: 检查 `requirements.txt` 是否包含所有依赖

### Q: 页面加载缓慢？
A: 免费服务器会有冷启动时间，正常现象

### Q: API 调用失败？
A: 确认 CORS 配置正确，已在 `app.py` 中设置

### Q: 如何更新部署？
A: 推送代码到 GitHub，部署平台会自动重新部署

## 📞 技术支持

如有部署问题，请检查：
1. Python 版本兼容性
2. 依赖包版本
3. 端口配置
4. 环境变量设置

## 🎯 推荐部署流程

对于快速测试，建议按以下顺序尝试：

1. **Railway** - 最简单快捷
2. **Render** - 功能完善
3. **Vercel** - 如果需要 CDN 加速
4. **Heroku** - 经典稳定选择

选择其中一个平台，几分钟就能获得可分享的线上链接！
