# 使用申报

在 EdgarTools 中，申报代表单个 SEC 申报文档。它提供了对申报元数据、内容和附件的访问。本指南涵盖了您需要了解的有关使用申报对象的所有信息。

## 获取申报

有几种方法可以获取申报对象：

### 从申报集合中

```python
from edgar import get_filings

# 获取所有公司的近期申报
filings = get_filings()
filing = filings[10]  # 获取第 11 个申报

print(filing)
print(type(filing))  # edgar._filings.Filing
```

### 从特定公司

```python
from edgar import Company

company = Company("AAPL")
filings = company.get_filings(form="10-K")
filing = filings.latest()

print(filing)
print(type(filing))  # edgar.entity.filings.EntityFiling
```

### 使用 `find()` 函数

```python
from edgar import find

# 按申报编号查找
filing = find("0001641172-25-017130")
```

### 直接构造

```python
from edgar import Filing

filing = Filing(
    form='10-Q',
    filing_date='2025-06-30',
    company='Polomar Health Services, Inc.',
    cik=1265521,
    accession_no='0001641172-25-017130'
)
```

## 申报类型和属性

EdgarTools 有两个主要的申报类，具有不同的属性集：

### 基本申报属性

基本的 `Filing` 类包括以下关键属性：

| 属性 | 描述 |
|---|---|
| `cik` | 公司的中央索引码 |
| `company` | 公司名称 |
| `form` | SEC 表格类型（例如，“10-K”、“8-K”） |
| `filing_date` | 申报提交给 SEC 的日期 |
| `report_date` | 报告的期间结束日期 |
| `accession_no` | 唯一的 SEC 申报编号 |

### 实体申报属性

当您从特定公司获取申报时，您会得到一个 `EntityFiling` 对象（`Filing` 的子类），它具有其他属性：

| 属性 | 描述 |
|---|---|
| `cik` | 公司的中央索引码 |
| `company` | 公司名称 |
| `form` | SEC 表格类型（例如，“10-K”、“8-K”） |
| `filing_date` | 申报提交给 SEC 的日期 |
| `report_date` | 报告的期间结束日期 |
| `acceptance_datetime` | SEC 接受时间戳 |
| `accession_no` | 唯一的 SEC 申报编号 |
| `file_number` | SEC 文件号 |
| `items` | 表格项目（尤其与 8-K 申报相关） |
| `size` | 申报大小（以字节为单位） |
| `primary_document` | 主文档文件名 |
| `primary_doc_description` | 主文档的描述 |
| `is_xbrl` | 申报是否包含 XBRL 数据 |
| `is_inline_xbrl` | 申报是否使用内联 XBRL 格式 |

## 访问申报内容

### 在浏览器中打开

在您的默认浏览器中打开主文档：

```python
filing.open()
```

### 打开申报主页

查看 SEC 的申报登录页面，该页面链接到所有文档和数据文件：

```python
filing.open_homepage()
```

### 在控制台/笔记本中查看

直接在您的控制台或 Jupyter 笔记本中预览申报内容：

```python
filing.view()
```

> **注意**：这将下载 HTML 内容并尽可能地以原始形式显示，但可能并不完美。要获得精确的副本，请使用 `filing.open()`。

### 获取原始内容

#### HTML 内容

```python
html_content = filing.html()
# 以字符串形式返回申报的 HTML 内容
```

#### 文本内容

```python
text_content = filing.text()
# 以纯文本形式返回申报的内容
```

## 使用附件

申报通常包含除主申报文档之外的多个文档和附件。

### 访问附件

```python
attachments = filing.attachments
print(f"附件数量：{len(attachments)}")
```

### 遍历附件

```python
for attachment in filing.attachments:
    print(f"文档：{attachment.document}")
    print(f"描述：{attachment.description}")
    print(f"类型：{attachment.type}")
    print("---")
```

### 获取特定附件

```python
# 获取第一个附件
first_attachment = filing.attachments[0]

# 按文档名称获取附件
attachment = filing.attachments["ex-10_1.htm"]
```

### 查看附件内容

```python
# 在控制台中查看文本/HTML 附件
attachment.view()

# 以字符串形式获取附件内容
content = attachment.content()
```

### 下载附件

```python
# 将所有附件下载到特定文件夹
filing.attachments.download("/path/to/download/folder")

# 下载特定附件
attachment.download("/path/to/save/file.htm")
```

## 常见用例

### 1. 分析最近的 10-K 申报

```python
from edgar import Company

apple = Company("AAPL")
latest_10k = apple.get_filings(form="10-K").latest()

print(f"申报日期：{latest_10k.filing_date}")
print(f"报告期：{latest_10k.report_date}")
print(f"XBRL 可用：{latest_10k.is_xbrl}")

# 查看业务部分
latest_10k.view()
```

### 2. 处理多个申报

```python
from edgar import get_filings

recent_filings = get_filings(form="8-K", limit=50)

for filing in recent_filings:
    if "earnings" in filing.text().lower():
        print(f"{filing.company} - {filing.filing_date}")
        # 处理与收益相关的 8-K
```

### 3. 提取附件

```python
filing = find("0001065280-24-000123")

# 查找所有附件
exhibits = [att for att in filing.attachments if att.document.startswith("ex-")]

for exhibit in exhibits:
    print(f"附件：{exhibit.document}")
    print(f"描述：{exhibit.description}")
    # 保存附件内容
    exhibit.download(f"./exhibits/{exhibit.document}")
```

## 错误处理

在使用申报时，请处理常见的异常：

```python
from edgar import Filing, EdgarError

try:
    filing = find("invalid-accession-number")
except EdgarError as e:
    print(f"找不到申报：{e}")

try:
    content = filing.html()
except Exception as e:
    print(f"下载内容时出错：{e}")
```

## 最佳实践

1.  **检查申报类型**：在处理之前使用 `filing.form` 确定申报的类型
2.  **验证 XBRL 可用性**：在尝试提取结构化数据之前检查 `filing.is_xbrl`
3.  **处理大文件**：某些申报可能非常大；对于大型附件，请考虑流式传输或部分下载
4.  **缓存内容**：在本地存储下载的内容以避免重复的 API 调用
5.  **遵守速率限制**：在处理许多申报时请注意 SEC 的速率限制

## 后续步骤

- 了解如何从启用 XBRL 的申报中[提取财务报表](extract-statements.md)
- 更详细地探索[申报附件](filing-attachments.md)
- 查看如何[筛选申报](filtering-filings.md)以查找特定类型的文档