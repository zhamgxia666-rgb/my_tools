import os
from utils.file_tools import parse_mode_file, create_structure

def run():
    print("=" * 50)
    print("        自定义位置创建目录结构工具")
    print("=" * 50)

    # 获取 mode.txt 路径（固定在项目根目录）
    base_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.join(base_dir, "..")
    mode_path = os.path.join(base_dir, "mode.txt")

    if not os.path.exists(mode_path):
        print(f"❌ 找不到 mode.txt 文件！")
        return

    # ====================== 关键：自定义输出路径 ======================
    target_path = input("\n请输入创建位置（例如 D:\\my_project）：").strip()
    # =================================================================

    if not target_path:
        print("❌ 路径不能为空！")
        return

    print(f"\n📂 即将创建到：{target_path}")
    print(f"📄 使用结构：mode.txt\n")

    # 解析并创建
    structure = parse_mode_file(mode_path)
    create_structure(target_path, structure)

    print("\n🎉 全部创建完成！")