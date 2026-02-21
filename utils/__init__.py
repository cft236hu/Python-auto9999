import os
import shutil
import re
import hashlib
from datetime import datetime
import time

def batch_rename(folder_path, pattern, replacement=None, prefix=None, suffix=None, 
                 start_number=1, extension=None):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return False
    files = os.listdir(folder_path)
    if extension:
        files = [f for f in files if f.endswith(extension)]
    success_count = 0
    for i, old_name in enumerate(files):
        old_path = os.path.join(folder_path, old_name)
        if os.path.isdir(old_path):
            continue
        name, ext = os.path.splitext(old_name)
        if pattern and replacement is not None:
            new_name = re.sub(pattern, replacement, name) + ext
        elif prefix or suffix:
            new_name = f"{prefix or ''}{name}{suffix or ''}{ext}"
        else:
            new_name = f"{start_number + i}{ext}"
        new_path = os.path.join(folder_path, new_name)
        if old_path != new_path:
            os.rename(old_path, new_path)
            print(f"重命名: {old_name} -> {new_name}")
            success_count += 1
    print(f"批量重命名完成: {success_count}个文件")
    return True

def organize_by_extension(folder_path, output_folder=None):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return False
    if output_folder is None:
        output_folder = folder_path
    extension_categories = {
        '图片': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
        '文档': ['.doc', '.docx', '.pdf', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
        '视频': ['.mp4', '.avi', '.mov', '.mkv', '.flv', '.wmv'],
        '音频': ['.mp3', '.wav', '.flac', '.aac', '.ogg'],
        '压缩包': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        '代码': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.h'],
    }
    moved_count = 0
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)
        if os.path.isdir(file_path):
            continue
        ext = os.path.splitext(file_name)[1].lower()
        category = '其他'
        for cat, extensions in extension_categories.items():
            if ext in extensions:
                category = cat
                break
        target_folder = os.path.join(output_folder, category)
        os.makedirs(target_folder, exist_ok=True)
        target_path = os.path.join(target_folder, file_name)
        if file_path != target_path:
            shutil.move(file_path, target_path)
            print(f"移动: {file_name} -> {category}/")
            moved_count += 1
    print(f"文件分类完成: 移动{moved_count}个文件")
    return True

def organize_by_date(folder_path, output_folder=None):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return False
    if output_folder is None:
        output_folder = folder_path
    moved_count = 0
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)
        if os.path.isdir(file_path):
            continue
        mod_time = os.path.getmtime(file_path)
        date = datetime.fromtimestamp(mod_time)
        date_folder = date.strftime('%Y-%m')
        target_folder = os.path.join(output_folder, date_folder)
        os.makedirs(target_folder, exist_ok=True)
        target_path = os.path.join(target_folder, file_name)
        if file_path != target_path:
            shutil.move(file_path, target_path)
            print(f"移动: {file_name} -> {date_folder}/")
            moved_count += 1
    print(f"按日期分类完成: 移动{moved_count}个文件")
    return True

def find_duplicates(folder_path, delete=False):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return []
    def get_file_hash(file_path):
        hash_md5 = hashlib.md5()
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    hash_dict = {}
    duplicates = []
    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)
        if os.path.isdir(file_path):
            continue
        file_hash = get_file_hash(file_path)
        if file_hash in hash_dict:
            duplicates.append({
                'original': hash_dict[file_hash],
                'duplicate': file_path
            })
            if delete:
                os.remove(file_path)
                print(f"删除重复文件: {file_name}")
        else:
            hash_dict[file_hash] = file_path
    print(f"找到{len(duplicates)}个重复文件")
    return duplicates

def find_files(folder_path, pattern=None, extension=None, min_size=None, max_size=None, 
               modified_after=None, modified_before=None):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return []
    results = []
    for root, dirs, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            if pattern and not re.search(pattern, file_name):
                continue
            if extension and not file_name.endswith(extension):
                continue
            file_size = os.path.getsize(file_path)
            if min_size and file_size < min_size:
                continue
            if max_size and file_size > max_size:
                continue
            mod_time = os.path.getmtime(file_path)
            if modified_after and mod_time < modified_after:
                continue
            if modified_before and mod_time > modified_before:
                continue
            results.append({
                'path': file_path,
                'name': file_name,
                'size': file_size,
                'modified': datetime.fromtimestamp(mod_time)
            })
    print(f"找到{len(results)}个文件")
    return results

def copy_files(file_list, destination):
    os.makedirs(destination, exist_ok=True)
    success_count = 0
    for file_path in file_list:
        if os.path.exists(file_path):
            file_name = os.path.basename(file_path)
            target_path = os.path.join(destination, file_name)
            if os.path.exists(target_path):
                name, ext = os.path.splitext(file_name)
                target_path = os.path.join(destination, f"{name}_{int(time.time())}{ext}")
            shutil.copy2(file_path, target_path)
            print(f"复制: {file_name}")
            success_count += 1
    print(f"复制完成: {success_count}个文件")
    return success_count

def move_files(file_list, destination):
    os.makedirs(destination, exist_ok=True)
    success_count = 0
    for file_path in file_list:
        if os.path.exists(file_path):
            file_name = os.path.basename(file_path)
            target_path = os.path.join(destination, file_name)
            if os.path.exists(target_path):
                name, ext = os.path.splitext(file_name)
                target_path = os.path.join(destination, f"{name}_{int(time.time())}{ext}")
            shutil.move(file_path, target_path)
            print(f"移动: {file_name}")
            success_count += 1
    print(f"移动完成: {success_count}个文件")
    return success_count

def delete_empty_folders(folder_path):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return 0
    deleted_count = 0
    for root, dirs, files in os.walk(folder_path, topdown=False):
        for dir_name in dirs:
            dir_path = os.path.join(root, dir_name)
            if not os.listdir(dir_path):
                os.rmdir(dir_path)
                print(f"删除空文件夹: {dir_path}")
                deleted_count += 1
    print(f"删除{deleted_count}个空文件夹")
    return deleted_count

def get_folder_size(folder_path):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return 0
    total_size = 0
    file_count = 0
    for root, dirs, files in os.walk(folder_path):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            total_size += os.path.getsize(file_path)
            file_count += 1
    return {
        'size_bytes': total_size,
        'size_readable': format_size(total_size),
        'file_count': file_count
    }

def format_size(size_bytes):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} PB"

def menu():
    print("\n" + "="*50)
    print("文件处理工具")
    print("="*50)
    print("1. 批量重命名文件")
    print("2. 按类型分类文件")
    print("3. 按日期分类文件")
    print("4. 查找重复文件")
    print("5. 搜索文件")
    print("6. 复制文件")
    print("7. 移动文件")
    print("8. 删除空文件夹")
    print("9. 查看文件夹大小")
    print("0. 返回主菜单")
    print("="*50)
    choice = input("请选择功能: ")
    return choice
