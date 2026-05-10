# 文件工具类：读取、写入
import os

def get_all_files(folder_path):
    """获取文件夹内所有文件"""
    files = []
    for f in os.listdir(folder_path):
        full_path = os.path.join(folder_path, f)
        if os.path.isfile(full_path):
            files.append(full_path)
    return files

def rename_file(old_path, new_path):
    """重命名文件"""
    os.rename(old_path, new_path)