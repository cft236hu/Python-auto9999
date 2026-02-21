"""
邮件通知模块
支持SMTP发送邮件通知
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


@dataclass
class EmailConfig:
    smtp_server: str
    smtp_port: int
    sender_email: str
    sender_password: str
    receiver_email: str
    sender_name: str = "期货预警系统"
    use_ssl: bool = True


class EmailNotifier:
    def __init__(self, config: EmailConfig):
        self.config = config
    
    def send(self, subject: str, content: str, html: bool = True) -> dict:
        try:
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = formataddr((self.config.sender_name, self.config.sender_email))
            msg['To'] = self.config.receiver_email
            
            if html:
                msg.attach(MIMEText(content, 'html', 'utf-8'))
            else:
                msg.attach(MIMEText(content, 'plain', 'utf-8'))
            
            if self.config.use_ssl and self.config.smtp_port == 465:
                with smtplib.SMTP_SSL(self.config.smtp_server, self.config.smtp_port) as server:
                    server.login(self.config.sender_email, self.config.sender_password)
                    server.sendmail(self.config.sender_email, self.config.receiver_email, msg.as_string())
            else:
                with smtplib.SMTP(self.config.smtp_server, self.config.smtp_port) as server:
                    if self.config.smtp_port == 587:
                        server.starttls()
                    server.login(self.config.sender_email, self.config.sender_password)
                    server.sendmail(self.config.sender_email, self.config.receiver_email, msg.as_string())
            
            logger.info(f"邮件发送成功: {subject}")
            return {"success": True, "message": "发送成功"}
        except Exception as e:
            logger.error(f"邮件发送失败: {e}")
            return {"success": False, "message": str(e)}


class EmailFuturesAlert:
    def __init__(self, config: EmailConfig):
        self.notifier = EmailNotifier(config)
        self.alert_history = []
    
    def send_price_alert(self, symbol: str, name: str, price: float,
                         change_pct: float, signal: str, reasons: List[str]) -> dict:
        signal_color = "#ff4757" if signal == "卖出" else "#00aa00"
        change_color = "#ff4757" if change_pct > 0 else "#00aa00"
        
        html = f"""
        <html>
        <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
            <div style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 20px; border-radius: 10px;">
                <h2 style="color: #00d4ff; margin-top: 0;">📊 期货预警通知</h2>
                <hr style="border: 1px solid #333;">
                <table style="width: 100%; color: #fff;">
                    <tr><td style="padding: 8px 0; color: #888;">品种:</td><td style="padding: 8px 0;"><strong>{symbol} {name}</strong></td></tr>
                    <tr><td style="padding: 8px 0; color: #888;">最新价:</td><td style="padding: 8px 0;"><strong>{price:.2f}</strong></td></tr>
                    <tr><td style="padding: 8px 0; color: #888;">涨跌幅:</td><td style="padding: 8px 0; color: {change_color};"><strong>{change_pct:+.2f}%</strong></td></tr>
                    <tr><td style="padding: 8px 0; color: #888;">信号:</td><td style="padding: 8px 0; color: {signal_color};"><strong>{signal}</strong></td></tr>
                </table>
                <h3 style="color: #00d4ff;">📋 分析原因</h3>
                <ul style="color: #ccc;">
        """
        for reason in reasons:
            html += f"<li>{reason}</li>"
        html += f"""
                </ul>
                <hr style="border: 1px solid #333;">
                <p style="color: #666; font-size: 12px;">时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
        </body>
        </html>
        """
        result = self.notifier.send(f"【期货预警】{symbol} {signal}", html)
        self.alert_history.append({'type': 'price_alert', 'symbol': symbol, 'time': datetime.now().isoformat()})
        return result
    
    def send_macd_signal(self, symbol: str, name: str, price: float,
                         macd_trend: str, macd: float, signal_line: float, histogram: float) -> dict:
        trend_color = "#00aa00" if macd_trend == "金叉" else "#ff4757" if macd_trend == "死叉" else "#888"
        html = f"""
        <html>
        <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
            <div style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 20px; border-radius: 10px;">
                <h2 style="color: #00d4ff; margin-top: 0;">📈 MACD信号预警</h2>
                <hr style="border: 1px solid #333;">
                <table style="width: 100%; color: #fff;">
                    <tr><td style="padding: 8px 0; color: #888;">品种:</td><td style="padding: 8px 0;"><strong>{symbol} {name}</strong></td></tr>
                    <tr><td style="padding: 8px 0; color: #888;">最新价:</td><td style="padding: 8px 0;"><strong>{price:.2f}</strong></td></tr>
                    <tr><td style="padding: 8px 0; color: #888;">MACD趋势:</td><td style="padding: 8px 0; color: {trend_color};"><strong>{macd_trend}</strong></td></tr>
                </table>
                <h3 style="color: #00d4ff;">📊 指标详情</h3>
                <table style="width: 100%; color: #ccc; background: rgba(255,255,255,0.05); border-radius: 5px; padding: 10px;">
                    <tr><td style="padding: 5px;">MACD:</td><td>{macd:.4f}</td></tr>
                    <tr><td style="padding: 5px;">信号线:</td><td>{signal_line:.4f}</td></tr>
                    <tr><td style="padding: 5px;">柱状图:</td><td>{histogram:.4f}</td></tr>
                </table>
                <hr style="border: 1px solid #333;">
                <p style="color: #666; font-size: 12px;">时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
        </body>
        </html>
        """
        return self.notifier.send(f"【MACD信号】{symbol} {macd_trend}", html)
    
    def send_system_alert(self, level: str, message: str, details: str = "") -> dict:
        level_colors = {'info': '#00d4ff', 'warning': '#ffc107', 'error': '#ff4757', 'critical': '#ff0000'}
        level_color = level_colors.get(level, '#888')
        html = f"""
        <html>
        <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto;">
            <div style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); padding: 20px; border-radius: 10px;">
                <h2 style="color: #00d4ff; margin-top: 0;">⚙️ 系统通知</h2>
                <hr style="border: 1px solid #333;">
                <p style="color: {level_color};"><strong>级别: {level.upper()}</strong></p>
                <p style="color: #fff;"><strong>信息:</strong> {message}</p>
        """
        if details:
            html += f'<p style="color: #ccc;"><strong>详情:</strong> {details}</p>'
        html += f"""
                <hr style="border: 1px solid #333;">
                <p style="color: #666; font-size: 12px;">时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
        </body>
        </html>
        """
        return self.notifier.send(f"【系统通知】{level}", html)


def create_email_notifier(smtp_server: str, smtp_port: int, sender_email: str,
                          sender_password: str, receiver_email: str,
                          sender_name: str = "期货预警系统") -> EmailFuturesAlert:
    config = EmailConfig(
        smtp_server=smtp_server, smtp_port=smtp_port,
        sender_email=sender_email, sender_password=sender_password,
        receiver_email=receiver_email, sender_name=sender_name
    )
    return EmailFuturesAlert(config)
