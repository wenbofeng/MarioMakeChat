import os

# 1. 设置要统计的文件后缀
EXTENSIONS = {'.py', '.html', '.css', '.js'}

# 2. 设置要忽略的文件夹（防止扫描模型和缓存）
EXCLUDE_DIRS = {'.git', 'venv', '.venv', 'build', 'dist', '__pycache__', 'models', 'backups', 'users', 'dmg_build'}

def count_file(filepath):
    """读取单个文件，返回行数和字符数"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            # 统计字符数
            chars = len(content)
            # 统计行数（按换行符切割）
            lines = len(content.splitlines())
            return lines, chars
    except Exception as e:
        return 0, 0

def main():
    total_lines = 0
    total_chars = 0
    total_files = 0
    
    # 用于分类统计的字典
    stats = {ext: {'lines': 0, 'chars': 0, 'files': 0} for ext in EXTENSIONS}

    print("🔍 正在扫描并统计代码量...\n")

    for root, dirs, files in os.walk('.'):
        # 过滤掉不需要遍历的文件夹
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        
        for file in files:
            # 🚨 智能过滤：跳过第三方压缩库（如 marked.min.js），不然数据会爆炸
            if '.min.' in file:
                continue
                
            ext = os.path.splitext(file)[1].lower()
            if ext in EXTENSIONS:
                filepath = os.path.join(root, file)
                lines, chars = count_file(filepath)
                
                # 累加分类数据
                stats[ext]['lines'] += lines
                stats[ext]['chars'] += chars
                stats[ext]['files'] += 1
                
                # 累加总计数据
                total_lines += lines
                total_chars += chars
                total_files += 1

    # 打印华丽的报告
    print("=" * 45)
    print("📊 MarioMakeChat 项目代码统计报告")
    print("=" * 45)
    
    # 分类打印
    for ext, data in stats.items():
        if data['files'] > 0:
            print(f"📁 {ext:<6} | 文件数: {data['files']:<3} | 行数: {data['lines']:<5} | 字符数: {data['chars']}")
            
    print("-" * 45)
    print(f"🏆 总计: {total_files} 个文件")
    print(f"📝 总行数: {total_lines} 行")
    print(f"✍️ 总字符数: {total_chars} 个字符")
    print("=" * 45)
    print("✨ FMC SMO，这就是你打下的江山！")

if __name__ == '__main__':
    main()