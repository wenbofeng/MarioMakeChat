#!/bin/bash
# ==========================================
# 🎂 MarioMakeChat V10.3.0 终极智能启动脚本
# ==========================================

GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}==========================================${NC}"
echo -e "${BLUE}   🎂 MarioMakeChat V10.3.0 Birthday Ed.  ${NC}"
echo -e "${BLUE}==========================================${NC}"

# ==========================================
# 1. 自动定位 MarioMakeChat 目录
# ==========================================
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [[ "$(basename "$SCRIPT_DIR")" != "MarioMakeChat" ]]; then
    echo -e "${YELLOW}⚠️ 当前脚本不在 MarioMakeChat 目录，尝试自动寻找...${NC}"
    if [ -d "$HOME/Desktop/MarioMakeChat" ]; then
        cd "$HOME/Desktop/MarioMakeChat"
        echo -e "${GREEN}✅ 已自动切换到 $HOME/Desktop/MarioMakeChat${NC}"
    else
        echo -e "${RED}❌ 找不到 MarioMakeChat 目录，请手动 cd 到项目目录后再运行。${NC}"
        exit 1
    fi
else
    echo -e "${GREEN}✅ 已定位到 MarioMakeChat 目录：$(pwd)${NC}"
fi

# ==========================================
# 2. 自动激活 qwen_env
# ==========================================
if [ "$CONDA_DEFAULT_ENV" != "qwen_env" ]; then
    echo -e "${YELLOW}🔄 当前不在 qwen_env，正在自动切换...${NC}"

    if [ -f "/opt/miniconda3/etc/profile.d/conda.sh" ]; then
        source "/opt/miniconda3/etc/profile.d/conda.sh"
    elif [ -f "$HOME/miniconda3/etc/profile.d/conda.sh" ]; then
        source "$HOME/miniconda3/etc/profile.d/conda.sh"
    elif [ -f "$HOME/anaconda3/etc/profile.d/conda.sh" ]; then
        source "$HOME/anaconda3/etc/profile.d/conda.sh"
    else
        eval "$(conda shell.bash hook 2>/dev/null)"
    fi

    conda activate qwen_env
    if [ $? -ne 0 ]; then
        echo -e "${RED}❌ 无法激活 qwen_env，请检查 conda 环境是否存在。${NC}"
        exit 1
    fi
    echo -e "${GREEN}✅ 已进入 qwen_env 环境${NC}"
else
    echo -e "${GREEN}✅ 已在 qwen_env 环境中${NC}"
fi

# ==========================================
# 3. 全栈代码体检
# ==========================================
if command -v node &> /dev/null; then
    if [ -f "omni-check.js" ]; then
        echo -e "\n🔍 正在执行全栈代码体检..."
        node omni-check.js
        if [ $? -ne 0 ]; then
            echo -e "${RED}🚨 语法检查未通过，请先修复代码！${NC}"
            exit 1
        fi
    fi
else
    echo -e "${YELLOW}⚠️ 未检测到 Node.js，跳过 omni-check.js 体检。${NC}"
fi

# ==========================================
# 4. 清理 5001 端口
# ==========================================
echo -e "\n🧹 正在清理 5001 端口..."
PORT_PID=$(lsof -t -i:5001)
if [ -n "$PORT_PID" ]; then
    echo -e "发现占用进程 (PID: $PORT_PID)，正在清理..."
    kill -9 $PORT_PID 2>/dev/null
    sleep 1
fi

# ==========================================
# 5. 启动墨墨
# ==========================================
echo -e "\n🚀 正在启动墨墨 AI..."

python auto_momo.py &
SERVER_PID=$!

echo -e "\n⏳ 等待服务器就绪..."
sleep 4

echo -e "${GREEN}✅ 启动成功！正在打开浏览器...${NC}"
open "http://127.0.0.1:5001"

trap "echo -e '\n🛑 正在关闭墨墨...'; kill $SERVER_PID 2>/dev/null; exit" SIGINT SIGTERM

wait $SERVER_PID