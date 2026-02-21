import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import excel
import word
import pdf
import email
import utils
import futures

def main():
    while True:
        print("\n" + "=" * 50)
        print("    Python Auto - 办公自动化工具")
        print("=" * 50)
        print("1. Excel处理")
        print("2. Word处理")
        print("3. PDF处理")
        print("4. 邮件发送")
        print("5. 文件处理")
        print("6. 期货预警")
        print("0. 退出")
        print("=" * 50)
        
        choice = input("请选择功能: ").strip()
        
        if choice == "1":
            excel_menu()
        elif choice == "2":
            word_menu()
        elif choice == "3":
            pdf_menu()
        elif choice == "4":
            email_menu()
        elif choice == "5":
            file_menu()
        elif choice == "6":
            futures_menu()
        elif choice == "0":
            print("\n感谢使用，再见！")
            break
        else:
            print("无效选择，请重新输入")

def excel_menu():
    while True:
        choice = excel.menu()
        if choice == "0":
            break
        elif choice == "1":
            file_path = input("请输入Excel文件路径: ").strip('"')
            df = excel.read_excel(file_path)
            if df is not None:
                print(f"\n数据预览:\n{df.head()}")
        elif choice == "2":
            file_path = input("请输入输出文件路径: ").strip('"')
            print("支持格式: DataFrame / list / dict")
            data = input("请输入数据(示例: 1,2,3;4,5,6): ")
            rows = [row.split(',') for row in data.split(';')]
            excel.write_excel(file_path, rows)
        elif choice == "3":
            folder = input("请输入Excel文件夹路径: ").strip('"')
            output = input("请输入合并后文件路径: ").strip('"')
            excel.merge_excel_files(folder, output)
        elif choice == "4":
            file_path = input("请输入Excel文件路径: ").strip('"')
            column = input("请输入要拆分的列名: ")
            output_folder = input("请输入输出文件夹: ").strip('"')
            excel.split_excel_by_column(file_path, column, output_folder)
        elif choice == "5":
            file_path = input("请输入Excel文件路径: ").strip('"')
            excel.excel_to_csv(file_path)
        elif choice == "6":
            file_path = input("请输入Excel文件路径: ").strip('"')
            excel.auto_adjust_column_width(file_path)
        elif choice == "7":
            file_path = input("请输入Excel文件路径: ").strip('"')
            info = excel.get_excel_info(file_path)
            if info:
                for k, v in info.items():
                    print(f"{k}: {v}")
        input("\n按回车键继续...")

def word_menu():
    while True:
        choice = word.menu()
        if choice == "0":
            break
        elif choice == "1":
            file_path = input("请输入Word文件路径: ").strip('"')
            content = word.read_docx(file_path)
            if content:
                print(f"\n内容:\n{content[:500]}...")
        elif choice == "2":
            file_path = input("请输入输出文件路径: ").strip('"')
            title = input("请输入标题(可选): ")
            content = input("请输入内容: ")
            word.write_docx(file_path, content, title if title else None)
        elif choice == "3":
            template = input("请输入模板文件路径: ").strip('"')
            output = input("请输入输出文件路径: ").strip('"')
            print("输入替换内容(格式: key=value,每行一个)")
            replacements = {}
            while True:
                line = input()
                if not line:
                    break
                k, v = line.split('=', 1)
                replacements[k.strip()] = v.strip()
            word.fill_template(template, output, replacements)
        elif choice == "4":
            template = input("请输入模板文件路径: ").strip('"')
            output_folder = input("请输入输出文件夹: ").strip('"')
            print("批量生成功能需要准备数据列表，请参考代码示例")
        elif choice == "5":
            print("输入要合并的文件路径(每行一个，空行结束):")
            files = []
            while True:
                f = input().strip('"')
                if not f:
                    break
                files.append(f)
            output = input("请输入输出文件路径: ").strip('"')
            word.merge_docx_files(files, output)
        elif choice == "6":
            file_path = input("请输入Word文件路径: ").strip('"')
            old_text = input("请输入要替换的文字: ")
            new_text = input("请输入新文字: ")
            word.replace_text(file_path, old_text, new_text)
        elif choice == "7":
            file_path = input("请输入Word文件路径: ").strip('"')
            tables = word.extract_tables(file_path)
            if tables:
                for i, table in enumerate(tables):
                    print(f"\n表格{i+1}:")
                    for row in table[:5]:
                        print(row)
        elif choice == "8":
            file_path = input("请输入Word文件路径: ").strip('"')
            info = word.get_docx_info(file_path)
            if info:
                for k, v in info.items():
                    print(f"{k}: {v}")
        input("\n按回车键继续...")

def pdf_menu():
    while True:
        choice = pdf.menu()
        if choice == "0":
            break
        elif choice == "1":
            print("输入要合并的PDF文件路径(每行一个，空行结束):")
            files = []
            while True:
                f = input().strip('"')
                if not f:
                    break
                files.append(f)
            output = input("请输入输出文件路径: ").strip('"')
            pdf.merge_pdfs(files, output)
        elif choice == "2":
            file_path = input("请输入PDF文件路径: ").strip('"')
            output_folder = input("请输入输出文件夹: ").strip('"')
            pages = input("每个文件几页? (默认1): ")
            pdf.split_pdf(file_path, output_folder, int(pages) if pages else 1)
        elif choice == "3":
            file_path = input("请输入PDF文件路径: ").strip('"')
            pages = input("请输入要提取的页码(逗号分隔): ")
            page_list = [int(p.strip()) for p in pages.split(',')]
            output = input("请输入输出文件路径: ").strip('"')
            pdf.extract_pdf_pages(file_path, page_list, output)
        elif choice == "4":
            file_path = input("请输入PDF文件路径: ").strip('"')
            text = pdf.extract_text_from_pdf(file_path)
            if text:
                print(f"\n提取的文字:\n{text[:1000]}...")
        elif choice == "5":
            output = input("请输入输出文件路径: ").strip('"')
            title = input("请输入标题(可选): ")
            print("请输入文字内容(空行结束):")
            lines = []
            while True:
                line = input()
                if not line:
                    break
                lines.append(line)
            pdf.text_to_pdf('\n'.join(lines), output, title if title else None)
        elif choice == "6":
            file_path = input("请输入PDF文件路径: ").strip('"')
            output_folder = input("请输入输出文件夹: ").strip('"')
            pdf.pdf_to_images(file_path, output_folder)
        elif choice == "7":
            file_path = input("请输入PDF文件路径: ").strip('"')
            watermark = input("请输入水印文字: ")
            output = input("请输入输出文件路径: ").strip('"')
            pdf.add_watermark(file_path, watermark, output)
        elif choice == "8":
            file_path = input("请输入PDF文件路径: ").strip('"')
            output = input("请输入输出文件路径: ").strip('"')
            rotation = input("旋转角度(90/180/270, 默认90): ")
            pdf.rotate_pdf(file_path, output, int(rotation) if rotation else 90)
        elif choice == "9":
            file_path = input("请输入PDF文件路径: ").strip('"')
            info = pdf.get_pdf_info(file_path)
            if info:
                for k, v in info.items():
                    print(f"{k}: {v}")
        input("\n按回车键继续...")

def email_menu():
    while True:
        choice = email.menu()
        if choice == "0":
            break
        elif choice == "1":
            email.list_smtp_servers()
            smtp = input("请输入SMTP服务器: ")
            port = input("请输入端口(默认465): ")
            username = input("请输入邮箱地址: ")
            password = input("请输入授权码/密码: ")
            to_email = input("请输入收件人邮箱: ")
            subject = input("请输入邮件主题: ")
            print("请输入邮件内容(空行结束):")
            lines = []
            while True:
                line = input()
                if not line:
                    break
                lines.append(line)
            email.send_email(smtp, int(port) if port else 465, username, password,
                           [to_email], subject, '\n'.join(lines))
        elif choice == "2":
            print("批量发送功能需要准备收件人列表，请参考代码示例")
        elif choice == "3":
            print("模板发送功能需要准备模板，请参考代码示例")
        elif choice == "4":
            email.list_smtp_servers()
        elif choice == "5":
            smtp = input("请输入SMTP服务器: ")
            port = input("请输入端口(默认465): ")
            username = input("请输入邮箱地址: ")
            password = input("请输入授权码/密码: ")
            email.test_smtp_connection(smtp, int(port) if port else 465, username, password)
        input("\n按回车键继续...")

def file_menu():
    while True:
        choice = utils.menu()
        if choice == "0":
            break
        elif choice == "1":
            folder = input("请输入文件夹路径: ").strip('"')
            prefix = input("请输入前缀(可选): ")
            suffix = input("请输入后缀(可选): ")
            utils.batch_rename(folder, None, prefix=prefix if prefix else None, 
                             suffix=suffix if suffix else None)
        elif choice == "2":
            folder = input("请输入文件夹路径: ").strip('"')
            utils.organize_by_extension(folder)
        elif choice == "3":
            folder = input("请输入文件夹路径: ").strip('"')
            utils.organize_by_date(folder)
        elif choice == "4":
            folder = input("请输入文件夹路径: ").strip('"')
            delete = input("是否删除重复文件? (y/n): ").lower() == 'y'
            utils.find_duplicates(folder, delete)
        elif choice == "5":
            folder = input("请输入搜索路径: ").strip('"')
            pattern = input("请输入文件名模式(正则,可选): ")
            ext = input("请输入文件扩展名(如.pdf, 可选): ")
            results = utils.find_files(folder, pattern if pattern else None,
                                      ext if ext else None)
            for r in results[:20]:
                print(f"{r['name']} - {r['size']} bytes")
        elif choice == "6":
            print("输入要复制的文件路径(每行一个，空行结束):")
            files = []
            while True:
                f = input().strip('"')
                if not f:
                    break
                files.append(f)
            dest = input("请输入目标文件夹: ").strip('"')
            utils.copy_files(files, dest)
        elif choice == "7":
            print("输入要移动的文件路径(每行一个，空行结束):")
            files = []
            while True:
                f = input().strip('"')
                if not f:
                    break
                files.append(f)
            dest = input("请输入目标文件夹: ").strip('"')
            utils.move_files(files, dest)
        elif choice == "8":
            folder = input("请输入文件夹路径: ").strip('"')
            utils.delete_empty_folders(folder)
        elif choice == "9":
            folder = input("请输入文件夹路径: ").strip('"')
            info = utils.get_folder_size(folder)
            print(f"总大小: {info['size_readable']}")
            print(f"文件数: {info['file_count']}")
        input("\n按回车键继续...")

def futures_menu():
    while True:
        choice = futures.menu()
        if choice == "0":
            break
        elif choice == "1":
            smtp = input("SMTP服务器(默认smtp.qq.com): ") or "smtp.qq.com"
            port = input("端口(默认465): ") or "465"
            sender = input("发件人邮箱: ")
            password = input("授权码: ")
            receiver = input("收件人邮箱: ")
            symbol = input("品种代码: ")
            name = input("品种名称: ")
            price = float(input("最新价: "))
            change = float(input("涨跌幅%: "))
            signal = input("信号(买入/卖出): ")
            reasons = input("原因(逗号分隔): ").split(',')
            notifier = futures.create_email_notifier(smtp, int(port), sender, password, receiver)
            notifier.send_price_alert(symbol, name, price, change, signal, reasons)
        elif choice == "2":
            smtp = input("SMTP服务器(默认smtp.qq.com): ") or "smtp.qq.com"
            port = input("端口(默认465): ") or "465"
            sender = input("发件人邮箱: ")
            password = input("授权码: ")
            receiver = input("收件人邮箱: ")
            symbol = input("品种代码: ")
            name = input("品种名称: ")
            price = float(input("最新价: "))
            trend = input("MACD趋势(金叉/死叉): ")
            macd = float(input("MACD值: "))
            signal_line = float(input("信号线值: "))
            histogram = float(input("柱状图值: "))
            notifier = futures.create_email_notifier(smtp, int(port), sender, password, receiver)
            notifier.send_macd_signal(symbol, name, price, trend, macd, signal_line, histogram)
        elif choice == "3":
            smtp = input("SMTP服务器(默认smtp.qq.com): ") or "smtp.qq.com"
            port = input("端口(默认465): ") or "465"
            sender = input("发件人邮箱: ")
            password = input("授权码: ")
            receiver = input("收件人邮箱: ")
            level = input("级别(info/warning/error): ")
            message = input("消息: ")
            details = input("详情(可选): ")
            notifier = futures.create_email_notifier(smtp, int(port), sender, password, receiver)
            notifier.send_system_alert(level, message, details)
        elif choice == "4":
            smtp = input("SMTP服务器(默认smtp.qq.com): ") or "smtp.qq.com"
            port = input("端口(默认465): ") or "465"
            sender = input("发件人邮箱: ")
            password = input("授权码: ")
            receiver = input("收件人邮箱: ")
            notifier = futures.create_email_notifier(smtp, int(port), sender, password, receiver)
            notifier.send_price_alert("test", "测试品种", 100.0, 1.5, "买入", ["测试邮件"])
        input("\n按回车键继续...")

if __name__ == "__main__":
    main()
