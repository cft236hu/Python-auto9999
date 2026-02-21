import os

def merge_pdfs(file_list, output_path):
    try:
        from PyPDF2 import PdfMerger
        merger = PdfMerger()
        for file_path in file_list:
            if os.path.exists(file_path):
                merger.append(file_path)
                print(f"添加: {file_path}")
            else:
                print(f"文件不存在，跳过: {file_path}")
        merger.write(output_path)
        merger.close()
        print(f"合并完成: {output_path}")
        return True
    except Exception as e:
        print(f"合并失败: {e}")
        return False

def split_pdf(file_path, output_folder, pages_per_file=1):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    try:
        from PyPDF2 import PdfReader, PdfWriter
        os.makedirs(output_folder, exist_ok=True)
        reader = PdfReader(file_path)
        total_pages = len(reader.pages)
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        file_count = 0
        for i in range(0, total_pages, pages_per_file):
            writer = PdfWriter()
            for j in range(i, min(i + pages_per_file, total_pages)):
                writer.add_page(reader.pages[j])
            output_path = os.path.join(output_folder, f"{base_name}_{file_count + 1}.pdf")
            with open(output_path, 'wb') as f:
                writer.write(f)
            print(f"生成: {output_path}")
            file_count += 1
        print(f"拆分完成: 共{file_count}个文件")
        return True
    except Exception as e:
        print(f"拆分失败: {e}")
        return False

def extract_pdf_pages(file_path, page_list, output_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    try:
        from PyPDF2 import PdfReader, PdfWriter
        reader = PdfReader(file_path)
        writer = PdfWriter()
        for page_num in page_list:
            if 1 <= page_num <= len(reader.pages):
                writer.add_page(reader.pages[page_num - 1])
                print(f"提取第{page_num}页")
            else:
                print(f"页码{page_num}超出范围，跳过")
        with open(output_path, 'wb') as f:
            writer.write(f)
        print(f"提取完成: {output_path}")
        return True
    except Exception as e:
        print(f"提取失败: {e}")
        return False

def extract_text_from_pdf(file_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return None
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(file_path)
        text = ""
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += f"\n--- 第{i+1}页 ---\n{page_text}"
        print(f"提取完成: 共{len(reader.pages)}页")
        return text
    except Exception as e:
        print(f"提取失败: {e}")
        return None

def text_to_pdf(text, output_path, title=None):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        c = canvas.Canvas(output_path, pagesize=A4)
        width, height = A4
        y = height - 50
        if title:
            c.setFont("Helvetica-Bold", 20)
            c.drawCentredString(width/2, y, title)
            y -= 40
        lines = text.split('\n')
        c.setFont("Helvetica", 12)
        for line in lines:
            if y < 50:
                c.showPage()
                y = height - 50
                c.setFont("Helvetica", 12)
            c.drawString(50, y, line[:100])
            y -= 15
        c.save()
        print(f"生成完成: {output_path}")
        return True
    except Exception as e:
        print(f"生成失败: {e}")
        return False

def pdf_to_images(file_path, output_folder, image_format='PNG'):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    try:
        from pdf2image import convert_from_path
        os.makedirs(output_folder, exist_ok=True)
        images = convert_from_path(file_path)
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        for i, image in enumerate(images):
            output_path = os.path.join(output_folder, f"{base_name}_{i+1}.{image_format.lower()}")
            image.save(output_path, image_format.upper())
            print(f"生成: {output_path}")
        print(f"转换完成: 共{len(images)}张图片")
        return True
    except Exception as e:
        print(f"转换失败: {e}")
        print("提示: 需要安装poppler，请访问 https://github.com/oschwartz10612/poppler-windows/releases")
        return False

def add_watermark(file_path, watermark_text, output_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    try:
        from PyPDF2 import PdfReader, PdfWriter
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from reportlab.lib import colors
        import io
        packet = io.BytesIO()
        c = canvas.Canvas(packet, pagesize=A4)
        width, height = A4
        c.setFont("Helvetica", 40)
        c.setFillColor(colors.grey, alpha=0.3)
        c.saveState()
        c.translate(width/2, height/2)
        c.rotate(45)
        c.drawCentredString(0, 0, watermark_text)
        c.restoreState()
        c.save()
        packet.seek(0)
        watermark = PdfReader(packet)
        reader = PdfReader(file_path)
        writer = PdfWriter()
        for page in reader.pages:
            page.merge_page(watermark.pages[0])
            writer.add_page(page)
        with open(output_path, 'wb') as f:
            writer.write(f)
        print(f"水印添加完成: {output_path}")
        return True
    except Exception as e:
        print(f"添加水印失败: {e}")
        return False

def get_pdf_info(file_path):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return None
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(file_path)
        info = {
            "文件名": os.path.basename(file_path),
            "页数": len(reader.pages),
            "文件大小": f"{os.path.getsize(file_path) / 1024:.2f} KB",
            "加密": reader.is_encrypted
        }
        if reader.metadata:
            for key, value in reader.metadata.items():
                info[key] = value
        return info
    except Exception as e:
        print(f"获取信息失败: {e}")
        return None

def rotate_pdf(file_path, output_path, rotation=90):
    if not os.path.exists(file_path):
        print(f"文件不存在: {file_path}")
        return False
    try:
        from PyPDF2 import PdfReader, PdfWriter
        reader = PdfReader(file_path)
        writer = PdfWriter()
        for page in reader.pages:
            page.rotate(rotation)
            writer.add_page(page)
        with open(output_path, 'wb') as f:
            writer.write(f)
        print(f"旋转完成: {output_path}")
        return True
    except Exception as e:
        print(f"旋转失败: {e}")
        return False

def menu():
    print("\n" + "="*50)
    print("PDF 处理工具")
    print("="*50)
    print("1. 合并多个PDF")
    print("2. 拆分PDF")
    print("3. 提取指定页面")
    print("4. 提取PDF文字")
    print("5. 文字转PDF")
    print("6. PDF转图片")
    print("7. 添加水印")
    print("8. 旋转PDF")
    print("9. 查看PDF信息")
    print("0. 返回主菜单")
    print("="*50)
    choice = input("请选择功能: ")
    return choice
