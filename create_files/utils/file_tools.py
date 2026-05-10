import os
import re

def clean_name(line):
    line = line.split("#")[0].split("//")[0].strip()
    return line

def parse_mode_file(mode_path):
    with open(mode_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    items = []
    current_path = []

    for line in lines:
        raw_line = line.rstrip()
        line_stripped = raw_line.strip()

        if not line_stripped or line_stripped.startswith("team."):
            continue

        line_clean = re.sub(r"[├└│─]", "", raw_line)
        name = clean_name(line_clean)

        if not name:
            continue

        indent = len(raw_line) - len(raw_line.lstrip())
        level = indent // 4

        if level < len(current_path):
            current_path = current_path[:level]

        current_path.append(name)
        items.append((list(current_path), name))
        current_path.pop()

    return items

def create_structure(target_path, structure):
    for path_parts, _ in structure:
        full_path = os.path.join(target_path, *path_parts)

        if "." in path_parts[-1]:
            folder = os.path.dirname(full_path)
            os.makedirs(folder, exist_ok=True)
            with open(full_path, "w", encoding="utf-8") as f:
                f.write("")
            print(f"✅ 文件：{full_path}")
        else:
            os.makedirs(full_path, exist_ok=True)
            print(f"📂 文件夹：{full_path}")