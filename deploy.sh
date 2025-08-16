#!/bin/bash

echo "🚀 饮食DNA美食家 - 线上部署助手"
echo "=================================="
echo ""
echo "请选择部署平台："
echo "1. Railway（推荐，最简单）"
echo "2. Render（功能完善）"
echo "3. Heroku（经典选择）"
echo "4. 查看部署状态"
echo "5. 本地测试"
echo ""

read -p "请输入选项 (1-5): " choice

case $choice in
    1)
        echo "🚄 正在准备 Railway 部署..."
        echo ""
        echo "请按以下步骤操作："
        echo "1. 访问: https://railway.app/"
        echo "2. 使用 GitHub 登录"
        echo "3. 点击 'New Project' -> 'Deploy from GitHub repo'"
        echo "4. 选择此项目仓库"
        echo "5. Railway 会自动部署并提供域名"
        echo ""
        echo "📋 部署配置会自动检测："
        echo "   - Procfile: web: python app.py"
        echo "   - requirements.txt: 已包含所有依赖"
        echo "   - runtime.txt: python-3.9.18"
        ;;
    2)
        echo "🎨 正在准备 Render 部署..."
        echo ""
        echo "请按以下步骤操作："
        echo "1. 访问: https://render.com/"
        echo "2. 使用 GitHub 登录"
        echo "3. 点击 'New' -> 'Web Service'"
        echo "4. 连接此项目仓库"
        echo "5. 配置设置："
        echo "   - Build Command: pip install -r requirements.txt"
        echo "   - Start Command: python app.py"
        echo "   - Environment: FLASK_ENV=production"
        echo ""
        echo "📋 或使用 render.yaml 自动配置"
        ;;
    3)
        echo "⚡ 正在准备 Heroku 部署..."
        echo ""
        echo "请按以下步骤操作："
        echo "1. 安装 Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli"
        echo "2. 登录: heroku login"
        echo "3. 创建应用: heroku create your-app-name"
        echo "4. 设置环境变量: heroku config:set FLASK_ENV=production"
        echo "5. 部署: git push heroku main"
        echo ""
        echo "📋 需要的文件已准备："
        echo "   - Procfile"
        echo "   - requirements.txt" 
        echo "   - runtime.txt"
        ;;
    4)
        echo "🔍 检查部署状态..."
        echo ""
        echo "本地服务器状态："
        if pgrep -f "python.*app.py" > /dev/null; then
            echo "✅ 本地服务器运行中"
            echo "🌐 访问地址: http://localhost:8888"
        else
            echo "❌ 本地服务器未运行"
            echo "💡 运行 ./start.sh 启动本地服务器"
        fi
        echo ""
        echo "部署文件检查："
        files=("Procfile" "requirements.txt" "runtime.txt" "render.yaml")
        for file in "${files[@]}"; do
            if [ -f "$file" ]; then
                echo "✅ $file"
            else
                echo "❌ $file 缺失"
            fi
        done
        ;;
    5)
        echo "🧪 启动本地测试..."
        echo ""
        echo "正在启动本地服务器..."
        chmod +x start.sh
        ./start.sh
        ;;
    *)
        echo "❌ 无效选项，请重新运行脚本"
        ;;
esac

echo ""
echo "🎯 快速链接："
echo "📖 完整部署文档: ./DEPLOYMENT.md"
echo "🔧 本地启动脚本: ./start.sh"
echo "🌍 Railway: https://railway.app/"
echo "🎨 Render: https://render.com/"
echo "⚡ Heroku: https://heroku.com/"
echo ""
echo "💡 提示: 部署完成后，请测试所有页面功能"
echo "=================================="
