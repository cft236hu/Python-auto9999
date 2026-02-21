import os
import sys

def main():
    print("Python Auto - 办公自动化工具")
    print("=" * 40)
    print("1. Excel处理")
    print("2. Word处理")
    print("3. PDF处理")
    print("4. 邮件发送")
    print("5. 批量文件处理")
    print("0. 退出")
    print("=" * 40)
    
    choice = input("请选择功能: ")
    
    if choice == "1":
        print("Excel处理模块")
    elif choice == "2":
        print("Word处理模块")
    elif choice == "3":
        print("PDF处理模块")
    elif choice == "4":
        print("邮件发送模块")
    elif choice == "5":
        print("批量文件处理模块")
    elif choice == "0":
        print("退出程序")
    else:
        print("无效选择")

if __name__ == "__main__":
    main()
