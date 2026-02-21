import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def read_docx(file_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return None
    try:
        doc = Document(file_path)
        content = []
        for para in doc.paragraphs:
            content.append(para.text)
        print(f"成功读取: {file_path}")
        return '\n'.join(content)
    except Exception as e:
        print(f"读取失败: {e}")
        return None

def write_docx(file_path, content, title=None):
    try:
        doc = Document()
        if title:
            title_para = doc.add_heading(title, level=0)
            title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if isinstance(content, str):
            doc.add_paragraph(content)
        elif isinstance(content, list):
            for item in content:
                doc.add_paragraph(str(item))
        doc.save(file_path)
        print(f"成功写入: {file_path}")
        return True
    except Exception as e:
        print(f"写入失败: {e}")
        return False

def fill_template(template_path, output_path, replacements):
    if not os.path.exists(template_path):
        print(f"模板文件不存在: {template_path}")
        return False
    try:
        doc = Document(template_path)
        for para in doc.paragraphs:
            for key, value in replacements.items():
                if key in para.text:
                    for run in para.runs:
                        if key in run.text:
                            run.text = run.text.replace(key, str(value))
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        for key, value in replacements.items():
                            if key in para.text:
                                for run in para.runs:
                                    if key in run.text:
                                        run.text = run.text.replace(key, str(value))
        doc.save(output_path)
        print(f"模板填充完成: {output_path}")
        return True
    except Exception as e:
        print(f"模板填充失败: {e}")
        return False

def batch_fill_template(template_path, output_folder, data_list):
    if not os.path.exists(template_path):
        print(f"模板文件不存在: {template_path}")
        return False
    os.makedirs(output_folder, exist_ok=True)
    success_count = 0
    for i, replacements in enumerate(data_list):
        output_name = replacements.get('文件名', f'document_{i+1}')
        output_path = os.path.join(output_folder, f"{output_name}.docx")
        if fill_template(template_path, output_path, replacements):
            success_count += 1
    print(f"批量生成完成: 成功{success_count}/{len(data_list)}个")
    return success_count

def merge_docx_files(file_list, output_path):
    try:
        merged_doc = Document()
        for i, file_path in enumerate(file_list):
            if not os.path.exists(file_path):
                print(f"文件不存在，跳过: {file_path}")
                continue
            doc = Document(file_path)
            if i > 0:
                merged_doc.add_page_break()
            for element in doc.element.body:
                merged_doc.element.body.append(element)
        merged_doc.save(output_path)
        print(f"合并完成: {output_path}")
        return True
    except Exception as e:
        print(f"合并失败: {e}")
        return False

def replace_text(file_path, old_text, new_text, output_path=None):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    try:
        doc = Document(file_path)
        count = 0
        for para in doc.paragraphs:
            if old_text in para.text:
                for run in para.runs:
                    if old_text in run.text:
                        run.text = run.text.replace(old_text, new_text)
                        count += 1
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        if old_text in para.text:
                            for run in para.runs:
                                if old_text in run.text:
                                    run.text = run.text.replace(old_text, new_text)
                                    count += 1
        save_path = output_path if output_path else file_path
        doc.save(save_path)
        print(f"替换完成: 共替换{count}处 -> {save_path}")
        return True
    except Exception as e:
        print(f"替换失败: {e}")
        return False

def extract_tables(file_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return None
    try:
        doc = Document(file_path)
        tables_data = []
        for table in doc.tables:
            table_data = []
            for row in table.rows:
                row_data = [cell.text for cell in row.cells]
                table_data.append(row_data)
            tables_data.append(table_data)
        print(f"提取完成: 共{len(tables_data)}个表格")
        return tables_data
    except Exception as e:
        print(f"提取失败: {e}")
        return None

def get_docx_info(file_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return None
    try:
        doc = Document(file_path)
        info = {
            "文件名": os.path.basename(file_path),
            "段落数": len(doc.paragraphs),
            "表格数": len(doc.tables),
            "文件大小": f"{os.path.getsize(file_path) / 1024:.2f} KB"
        }
        return info
    except Exception as e:
        print(f"获取信息失败: {e}")
        return None

def menu():
    print("\n" + "="*50)
    print("Word 处理工具")
    print("="*50)
    print("1. 读取Word文档")
    print("2. 创建Word文档")
    print("3. 模板填充")
    print("4. 批量生成文档")
    print("5. 合并多个Word文档")
    print("6. 批量替换文字")
    print("7. 提取表格数据")
    print("8. 查看文档信息")
    print("0. 返回主菜单")
    print("="*50)
    choice = input("请选择功能: ")
    return choice
