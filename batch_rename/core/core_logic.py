# 核心业务逻辑
from utils.file_tools import get_all_files
from config.settings import FOLDER_PATH, PREFIX, START_NUM, ALLOW_EXT
import os


def run():
    files = get_all_files(FOLDER_PATH)
    num = START_NUM

    for f in files:
        ext = os.path.splitext(f)[1].lower()

        # 只重命名图片
        if ext not in ALLOW_EXT:
            continue

        dirname = os.path.dirname(f)
        new_name = f"{PREFIX}{num}{ext}"
        new_path = os.path.join(dirname, new_name)

        os.rename(f, new_path)
        print(f"重命名：{new_name}")
        num += 1

    print("✅ 图片批量重命名完成！")