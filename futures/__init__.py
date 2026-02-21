from .email_notifier import EmailConfig, EmailNotifier, EmailFuturesAlert, create_email_notifier

def menu():
    print("\n" + "="*50)
    print("期货预警工具")
    print("="*50)
    print("1. 发送价格预警")
    print("2. 发送MACD信号")
    print("3. 发送系统通知")
    print("4. 测试邮件发送")
    print("0. 返回主菜单")
    print("="*50)
    choice = input("请选择功能: ")
    return choice
