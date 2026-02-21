import os
import openpyxl
from openpyxl.utils import get_column_letter
import pandas as pd

def read_excel(file_path, sheet_name=None):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return None
    try:
        if sheet_name:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
        else:
            df = pd.read_excel(file_path)
        print(f"成功读取: {file_path}")
        return df
    except Exception as e:
        print(f"读取失败: {e}")
        return None

def write_excel(file_path, data, sheet_name="Sheet1"):
    try:
        if isinstance(data, pd.DataFrame):
            data.to_excel(file_path, sheet_name=sheet_name, index=False)
        elif isinstance(data, list):
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = sheet_name
            for row in data:
                ws.append(row)
            wb.save(file_path)
        elif isinstance(data, dict):
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = sheet_name
            for key, value in data.items():
                ws.append([key, value])
            wb.save(file_path)
        print(f"成功写入: {file_path}")
        return True
    except Exception as e:
        print(f"写入失败: {e}")
        return False

def merge_excel_files(folder_path, output_file):
    if not os.path.exists(folder_path):
        print(f"文件夹不存在: {folder_path}")
        return False
    all_data = []
    excel_files = [f for f in os.listdir(folder_path) if f.endswith(('.xlsx', '.xls'))]
    if not excel_files:
        print("没有找到Excel文件")
        return False
    for file in excel_files:
        file_path = os.path.join(folder_path, file)
        df = pd.read_excel(file_path)
        df['来源文件'] = file
        all_data.append(df)
    merged_df = pd.concat(all_data, ignore_index=True)
    merged_df.to_excel(output_file, index=False)
    print(f"合并完成: {output_file} (共{len(excel_files)}个文件)")
    return True

def split_excel_by_column(file_path, column_name, output_folder):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    os.makedirs(output_folder, exist_ok=True)
    df = pd.read_excel(file_path)
    if column_name not in df.columns:
        print(f"列名不存在: {column_name}")
        return False
    grouped = df.groupby(column_name)
    for name, group in grouped:
        safe_name = str(name).replace('/', '_').replace('\\', '_')
        output_path = os.path.join(output_folder, f"{safe_name}.xlsx")
        group.to_excel(output_path, index=False)
        print(f"已生成: {output_path}")
    print(f"拆分完成，共{len(grouped)}个文件")
    return True

def excel_to_csv(file_path, output_folder=None):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    if output_folder is None:
        output_folder = os.path.dirname(file_path)
    os.makedirs(output_folder, exist_ok=True)
    df = pd.read_excel(file_path)
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    output_path = os.path.join(output_folder, f"{base_name}.csv")
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"转换完成: {output_path}")
    return True

def auto_adjust_column_width(file_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    wb = openpyxl.load_workbook(file_path)
    for ws in wb.worksheets:
        for column in ws.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)
            for cell in column:
                try:
                    if cell.value:
                        cell_length = len(str(cell.value))
                        if cell_length > max_length:
                            max_length = cell_length
                except:
                    pass
            ws.column_dimensions[column_letter].width = max_length + 2
    wb.save(file_path)
    print(f"列宽调整完成: {file_path}")
    return True

def get_excel_info(file_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return None
    wb = openpyxl.load_workbook(file_path, read_only=True)
    info = {
        "文件名": os.path.basename(file_path),
        "工作表数量": len(wb.sheetnames),
        "工作表列表": wb.sheetnames,
        "文件大小": f"{os.path.getsize(file_path) / 1024:.2f} KB"
    }
    wb.close()
    return info

def menu():
    print("\n" + "="*50)
    print("Excel 处理工具")
    print("="*50)
    print("1. 读取Excel文件")
    print("2. 写入Excel文件")
    print("3. 合并多个Excel文件")
    print("4. 按列拆分Excel")
    print("5. Excel转CSV")
    print("6. 自动调整列宽")
    print("7. 查看Excel信息")
    print("0. 返回主菜单")
    print("="*50)
    choice = input("请选择功能: ")
    return choice
