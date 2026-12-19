import os
import subprocess
import sys
import requests
import time

def download_model():
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)
    
    print(f"📦 正在从云端下载模型...")
    response = requests.get(MODEL_URL, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    downloaded_size = 0

    with open(MODEL_PATH, "wb") as f:
        for chunk in response.iter_content(chunk_size=1024*1024):
            if chunk:
                f.write(chunk)
                downloaded_size += len(chunk)
                
                if total_size == 0:
                    print('SORRY，网络抽风了，喝杯茶再试一下')
                    return
                else:    
                    jin_du = round(downloaded_size / total_size * 100)
                    print(f'进度：{jin_du}', end='                                                      \r')

# 你的模型存放路径
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "1.5b_q4_k_m.gguf")

# 模型下载地址（你之前一键下载用的那个魔搭直链）
MODEL_URL = "https://modelscope.cn/api/v1/models/Qwen/Qwen2.5-1.5B-Instruct-GGUF/repo?Revision=master&FilePath=qwen2.5-1.5b-instruct-q4_k_m.gguf"

def download_model():
    """去云端搬运模型"""
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)
    
    print(f"📦 正在从云端下载模型，这可能需要一会儿...")
    # 这里用最基础的流式下载，不需要写进度条，你之前的代码里有了
    response = requests.get(MODEL_URL, stream=True)
    with open(MODEL_PATH, "wb") as f:
        for chunk in response.iter_content(chunk_size=1024*1024):
            if chunk:
                f.write(chunk)
    print("✅ 模型下载完成！")

def start_momo():
    """启动你的 Flask 服务器"""
    print("🚀 正在启动墨墨...")
    # 使用 subprocess 运行你的 server.py，这样我们可以在它退出后接着干别的事
    process = subprocess.Popen([sys.executable, "server.py"])
    process.wait() # 等待你按 Ctrl+C 关闭服务器

def clean_up():
    """用完即焚"""
    print("\n🧹 墨墨已关闭，正在清理本地空间...")
    if os.path.exists(MODEL_PATH):
        os.remove(MODEL_PATH)
        print("✅ 模型已删除，硬盘空间已释放！")

# ================= 主流程 =================
if __name__ == "__main__":
    try:
        # 1. 检查有没有模型
        if not os.path.exists(MODEL_PATH):
            download_model()
        else:
            print("✅ 发现本地已有模型，跳过下载。")
        
        # 2. 启动墨墨
        start_momo()
        
    except KeyboardInterrupt:
        # 捕获按下的 Ctrl+C，不报错退出
        print("\n🛑 收到停止信号...")
    finally:
        # 3. 无论怎么退出的，最后都清理空间
        clean_up()