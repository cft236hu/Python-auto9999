import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.utils import formataddr
import time

SMTP_SERVERS = {
    'QQ邮箱': {'host': 'smtp.qq.com', 'port': 465, 'ssl': True},
    '163邮箱': {'host': 'smtp.163.com', 'port': 465, 'ssl': True},
    '126邮箱': {'host': 'smtp.126.com', 'port': 465, 'ssl': True},
    'Gmail': {'host': 'smtp.gmail.com', 'port': 587, 'ssl': False},
    'Outlook': {'host': 'smtp.office365.com', 'port': 587, 'ssl': False},
    '阿里邮箱': {'host': 'smtp.aliyun.com', 'port': 465, 'ssl': True},
}

def send_email(smtp_server, smtp_port, username, password, to_list, subject, body, 
               from_name=None, html=False, attachments=None, use_ssl=True):
    try:
        msg = MIMEMultipart()
        msg['From'] = formataddr((from_name or username, username))
        msg['To'] = ', '.join(to_list)
        msg['Subject'] = subject
        content_type = 'html' if html else 'plain'
        msg.attach(MIMEText(body, content_type, 'utf-8'))
        if attachments:
            for file_path in attachments:
                if os.path.exists(file_path):
                    with open(file_path, 'rb') as f:
                        part = MIMEBase('application', 'octet-stream')
                        part.set_payload(f.read())
                        encoders.encode_base64(part)
                        filename = os.path.basename(file_path)
                        part.add_header('Content-Disposition', f'attachment; filename="{filename}"')
                        msg.attach(part)
                    print(f"添加附件: {file_path}")
                else:
                    print(f"附件不存在，跳过: {file_path}")
        if use_ssl:
            server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        else:
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
        server.login(username, password)
        server.sendmail(username, to_list, msg.as_string())
        server.quit()
        print(f"邮件发送成功 -> {', '.join(to_list)}")
        return True
    except Exception as e:
        print(f"邮件发送失败: {e}")
        return False

def batch_send_email(smtp_server, smtp_port, username, password, recipients, subject, body,
                     from_name=None, html=False, attachments=None, use_ssl=True, delay=1):
    success_count = 0
    for i, recipient in enumerate(recipients):
        if isinstance(recipient, dict):
            to_email = recipient.get('email')
            custom_subject = recipient.get('subject', subject)
            custom_body = recipient.get('body', body)
        else:
            to_email = recipient
            custom_subject = subject
            custom_body = body
        if send_email(smtp_server, smtp_port, username, password, [to_email], 
                      custom_subject, custom_body, from_name, html, attachments, use_ssl):
            success_count += 1
        if i < len(recipients) - 1:
            time.sleep(delay)
    print(f"批量发送完成: 成功{success_count}/{len(recipients)}")
    return success_count

def send_email_with_template(smtp_server, smtp_port, username, password, to_email, 
                              subject, template, replacements, from_name=None, 
                              html=False, attachments=None, use_ssl=True):
    body = template
    for key, value in replacements.items():
        body = body.replace(f'{{{key}}}', str(value))
    return send_email(smtp_server, smtp_port, username, password, [to_email], 
                      subject, body, from_name, html, attachments, use_ssl)

def get_smtp_config(email_type):
    if email_type in SMTP_SERVERS:
        return SMTP_SERVERS[email_type]
    print(f"不支持的邮箱类型: {email_type}")
    print(f"支持的邮箱: {', '.join(SMTP_SERVERS.keys())}")
    return None

def list_smtp_servers():
    print("\n支持的邮箱服务器:")
    print("-" * 40)
    for name, config in SMTP_SERVERS.items():
        ssl_str = "SSL" if config['ssl'] else "TLS"
        print(f"{name}: {config['host']}:{config['port']} ({ssl_str})")
    print("-" * 40)

def test_smtp_connection(smtp_server, smtp_port, username, password, use_ssl=True):
    try:
        if use_ssl:
            server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        else:
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
        server.login(username, password)
        server.quit()
        print("SMTP连接测试成功!")
        return True
    except Exception as e:
        print(f"SMTP连接测试失败: {e}")
        return False

def menu():
    print("\n" + "="*50)
    print("邮件发送工具")
    print("="*50)
    print("1. 发送单封邮件")
    print("2. 批量发送邮件")
    print("3. 使用模板发送")
    print("4. 查看支持的邮箱服务器")
    print("5. 测试SMTP连接")
    print("0. 返回主菜单")
    print("="*50)
    choice = input("请选择功能: ")
    return choice
