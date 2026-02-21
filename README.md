# Python Auto - 办公自动化脚本

用于Python办公自动化的脚本集合。

## 功能

### Excel处理
- 读取/写入Excel文件
- 合并多个Excel文件
- 按列拆分Excel
- Excel转CSV
- 自动调整列宽
- 查看Excel信息

### Word处理
- 读取/创建Word文档
- 模板填充
- 批量生成文档
- 合并多个Word文档
- 批量替换文字
- 提取表格数据

### PDF处理
- 合并多个PDF
- 拆分PDF
- 提取指定页面
- 提取PDF文字
- 文字转PDF
- PDF转图片
- 添加水印
- 旋转PDF

### 邮件发送
- 发送单封邮件
- 批量发送邮件
- 使用模板发送
- 支持附件
- 支持QQ/163/Gmail等邮箱

### 文件处理
- 批量重命名文件
- 按类型分类文件
- 按日期分类文件
- 查找重复文件
- 搜索文件
- 复制/移动文件
- 删除空文件夹
- 查看文件夹大小

### 期货预警
- 价格预警通知
- MACD信号预警
- 系统通知
- 精美HTML邮件模板
- 支持QQ/163等邮箱

## 安装

```bash
pip install -r requirements.txt
```

注意：PDF转图片功能需要安装 [poppler](https://github.com/oschwartz10612/poppler-windows/releases)

## 使用方法

```bash
python main.py
```

## 目录结构

```
Python-auto9999/
├── excel/          # Excel处理模块
├── word/           # Word处理模块
├── pdf/            # PDF处理模块
├── email/          # 邮件发送模块
├── utils/          # 文件处理工具
├── futures/        # 期货预警模块
├── main.py         # 主入口
├── requirements.txt
└── README.md
```

## 代码示例

```python
from excel import merge_excel_files, read_excel
from word import fill_template
from pdf import merge_pdfs
from email import send_email
from futures import create_email_notifier

merge_excel_files('./excels', 'merged.xlsx')
fill_template('template.docx', 'output.docx', {'{name}': '张三'})
merge_pdfs(['1.pdf', '2.pdf'], 'merged.pdf')
send_email('smtp.qq.com', 465, 'your@qq.com', 'password', ['to@example.com'], '主题', '内容')

notifier = create_email_notifier('smtp.qq.com', 465, 'your@qq.com', 'password', 'to@example.com')
notifier.send_price_alert('au2506', '黄金', 485.20, 2.35, '卖出', ['MACD死叉', '跌破均线'])
```
