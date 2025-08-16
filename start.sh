#!/bin/bash

echo "🍽️ 饮食DNA推荐美食家 - 启动脚本"
echo "=================================="

# 检查Python版本
python3 --version

# 检查是否存在虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建Python虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📚 安装依赖包..."
pip install -r requirements.txt

# 启动服务
echo "🚀 启动服务器..."
echo "前端界面将在 http://localhost:5000 打开"
echo "按 Ctrl+C 停止服务"
echo "=================================="

python app.py
