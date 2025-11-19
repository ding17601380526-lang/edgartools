# 备案 API 参考

`Filing` 类表示单个 SEC 备案，并提供对其文档、数据和元数据的访问。它作为 EdgarTools 中所有备案相关操作的基础。

## 类概述

```python
from edgar import Filing

class Filing:
    """表示单个 SEC 备案，可访问文档和数据。"""
```

## 构造函数

### Filing(cik, company, form, filing_date, accession_no)

使用基本备案信息创建 Filing 实例。

```python
Filing(
    cik: int,
    company: str, 
    form: str,
    filing_date: str,
    accession_no: str)
```

**参数：**
- `cik` (int)：备案实体的中央索引密钥
- `company` (str)：公司名称
- `form` (str)：SEC 表格类型（例如，“10-K”、“10-Q”、“8-K”）
- `filing_date` (str)：备案日期，格式为 YYYY-MM-DD
- `accession_no` (str)：SEC 访问号

**示例：**
```python
filing = Filing(
    cik=320193,
    company="Apple Inc.", 
    form="10-K",
    filing_date="2023-11-03",
    accession_no="0000320193-23-000106"
)
```

## 核心属性

### 基本信息

#### cik
```python
@property
def cik(self) -> int:
    ...
```
备案实体的中央索引密钥。

```python
print(filing.cik)  # 320193
```

#### company
```python
@property  
def company(self) -> str:
    ...
```
提交文档的公司名称。

```python
print(filing.company)  # "Apple Inc."
```

#### form
```python
@property
def form(self) -> str:
    ...
```
SEC 表格类型。

```python
print(filing.form)  # "10-K"
```

#### filing_date
```python
@property
def filing_date(self) -> str:
    ...
```
备案提交给 SEC 的日期。

```python
print(filing.filing_date)  # "2023-11-03"
```

#### accession_no / accession_number
```python
@property
def accession_no(self) -> str:
    ...

@property
def accession_number(self) -> str:  # 别名
    ...
```
SEC 访问号 - 备案的唯一标识符。

```python
print(filing.accession_no)  # "0000320193-23-000106"
```

#### period_of_report
```python
@property
def period_of_report(self) -> str:
    ...
```
备案的报告期。

```python
print(filing.period_of_report)  # "2023-09-30"
```

### 文档访问

#### document
```python
@property
def document(self) -> Attachment:
    ...
```
主要显示文档（通常是主要的 HTML 备案）。

```python
primary_doc = filing.document
print(primary_doc.document_type)  # "10-K"
```

#### primary_documents
```python
@property
def primary_documents(self) -> List[Attachment]:
    ...
```
备案中的所有主要文档。

```python
for doc in filing.primary_documents:
    print(f"{doc.sequence}: {doc.description}")
```

#### attachments
```python
@property
def attachments(self) -> Attachments:
    ...
```
备案中的所有附件和文档。

```python
attachments = filing.attachments
print(f"总附件数：{len(attachments)}")

# 遍历附件
for attachment in attachments:
    print(f"{attachment.sequence}: {attachment.description}")
```

#### exhibits
```python
@property
def exhibits(self) -> Attachments
```
备案中的所有附件（附件的子集）。

```python
exhibits = filing.exhibits
for exhibit in exhibits:
    print(f"附件 {exhibit.exhibit_number}: {exhibit.description}")
```

## 内容访问方法

### HTML 和文本内容

#### html()
```python
def html(self) -> Optional[str]
```
获取主要文档的 HTML 内容。

**返回：** HTML 内容字符串或 None（如果不可用）

**示例：**
```python
html_content = filing.html()
if html_content:
    print(f"HTML 长度：{len(html_content)} 个字符")
```

#### text()
```python
def text(self) -> str
```
将备案 HTML 转换为干净的纯文本。

**返回：** 纯文本内容

**示例：**
```python
text_content = filing.text()
print(text_content[:500])  # 前 500 个字符
```

#### markdown()
```python
def markdown(self) -> str
```
将备案转换为 Markdown 格式。

**返回：** Markdown 格式内容

**示例：**
```python
markdown_content = filing.markdown()
# 保存到文件
with open("filing.md", "w") as f:
    f.write(markdown_content)
```

#### xml()
```python
def xml(self) -> Optional[str]
```
如果备案包含 XML 数据，则获取 XML 内容。

**返回：** XML 内容或 None

**示例：**
```python
xml_content = filing.xml()
if xml_content:
    # 处理 XML 数据
    import xml.etree.ElementTree as ET
    root = ET.fromstring(xml_content)
```

#### full_text_submission()
```python
def full_text_submission(self) -> str
```
获取完整的文本提交文件。

**返回：** 完整提交文本

### 结构化数据访问

#### xbrl()
```python
def xbrl(self) -> Optional[XBRL]
```
如果备案包含 XBRL 数据，则获取 XBRL 文档。

**返回：** `XBRL` 对象或 None

**示例：**
```python
xbrl = filing.xbrl()
if xbrl:
    # 访问财务报表
    statements = xbrl.statements
    balance_sheet = statements.balance_sheet()
    income_statement = statements.income_statement()
```

#### obj() / data_object()
```python
def obj(self)
def data_object(self)  # 别名
```
根据备案表格类型获取结构化数据对象。

**返回：** 特定表格的对象（TenK、TenQ、EightK 等）

**示例：**
```python
# 对于 10-K 备案
tenk = filing.obj()
print(type(tenk))  # <class 'edgar.company_reports.TenK'>

# 访问财务数据
financials = tenk.financials
if financials:
    revenue = financials.income_statement().loc['Revenue']
```

#### financials
```python
@property
def financials(self) -> Optional[Financials]
```
提取财务报表（如果可用）（适用于 XBRL 备案）。

**返回：** `Financials` 对象或 None

**示例：**
```python
financials = filing.financials
if financials:
    balance_sheet = financials.balance_sheet
    income_statement = financials.income
    cash_flow = financials.cash_flow
```

### 解析和元数据

#### header
```python
@property
def header(self) -> FilingHeader
```
解析后的 SGML 头部信息。

**示例：**
```python
header = filing.header
print(header.acceptance_datetime)
print(header.filer_info)
```

#### sgml()
```python
def sgml(self) -> FilingSGML
```
获取备案的解析 SGML 结构。

**返回：** 包含解析文档结构的 `FilingSGML` 对象

**示例：**
```python
sgml = filing.sgml()
for doc in sgml.documents:
    print(f"文档类型：{doc.type}")
```

## URL 和文件属性

### URL

#### homepage_url / url
```python
@property
def homepage_url(self) -> str

@property
def url(self) -> str  # 别名
```
SEC 网站上备案主页的 URL。

**示例：**
```python
print(filing.homepage_url)
# https://www.sec.gov/Archives/edgar/data/320193/000032019323000106/0000320193-23-000106-index.html
```

#### filing_url
```python
@property
def filing_url(self) -> str
```
主要备案文档的 URL。

**示例：**
```python
print(filing.filing_url)
# https://www.sec.gov/Archives/edgar/data/320193/000032019323000106/aapl-20230930.htm
```

#### text_url
```python
@property
def text_url(self) -> str
```
备案文本版本的 URL。

**示例：**
```python
print(filing.text_url)
# https://www.sec.gov/Archives/edgar/data/320193/000032019323000106/0000320193-23-000106.txt
```

#### base_dir
```python
@property
def base_dir(self) -> str
```
所有备案文件的基本目录 URL。

**示例：**
```python
print(filing.base_dir)
# https://www.sec.gov/Archives/edgar/data/320193/000032019323000106/
```

## 交互式方法

### 查看和显示

#### view()
```python
def view(self)
```
在控制台或 Jupyter Notebook 中显示备案内容。

**示例：**
```python
filing.view()  # 显示格式化的备案内容
```

#### open()
```python
def open(self)
```
在默认 Web 浏览器中打开主要备案文档。

**示例：**
```python
filing.open()  # 在浏览器中打开备案
```

#### open_homepage()
```python
def open_homepage(self)
```
在默认 Web 浏览器中打开备案主页。

**示例：**
```python
filing.open_homepage()  # 打开备案索引页
```

#### serve()
```python
def serve(self, port: int = 8000)
```
在本地 HTTP 服务器上提供备案以供查看。

**参数：**
- `port` (int)：服务器的端口号（默认值：8000）

**示例：**
```python
filing.serve(port=8080)  # 在 http://localhost:8080 上提供服务
```

## 搜索和分析

### search()
```python
def search(self, query: str, regex: bool = False) -> List[str]
```
在备案内容中搜索文本。

**参数：**
- `query` (str)：搜索词或模式
- `regex` (bool)：是否将查询视为正则表达式（默认值：False）

**返回：** 匹配文本摘录列表

**示例：**
```python
# 简单文本搜索
results = filing.search("revenue")
print(f"找到 {len(results)} 处提及 'revenue'")

# 正则表达式搜索
email_results = filing.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', regex=True)
```

### sections()
```python
def sections(self) -> List[str]
```
获取可用的文档部分。

**返回：** 部分名称列表

**示例：**
```python
sections = filing.sections()
for section in sections:
    print(section)
# "项目 1", "项目 2", "第二部分" 等
```

## 实体和相关数据

### get_entity()
```python
def get_entity(self)
```
获取此备案的公司/实体对象。

**返回：** `Company` 或 `Entity` 对象

**示例：**
```python
entity = filing.get_entity()
print(f"实体：{entity.name}")
print(f"行业：{entity.industry}")
```

### as_company_filing()
```python
def as_company_filing(self)
```
转换为具有附加元数据的 EntityFiling。

**返回：** 具有增强属性的 `EntityFiling` 对象

### related_filings()
```python
def related_filings(self)
```
按文件编号获取相关备案。

**返回：** 相关备案

## 持久化和序列化

### 保存和加载

#### save()
```python
def save(self, directory_or_file: PathLike)
```
使用 pickle 序列化保存备案。

**参数：**
- `directory_or_file`：要保存到的目录或特定文件路径

**示例：**
```python
# 保存到目录
filing.save("./filings/")

# 保存到特定文件
filing.save("./apple_10k_2023.pkl")
```

#### load()
```python
@classmethod
def load(cls, path: PathLike) -> 'Filing'
```
从 pickle 文件加载备案。

**参数：**
- `path`：pickle 文件的路径

**返回：** `Filing` 对象

**示例：**
```python
loaded_filing = Filing.load("./apple_10k_2023.pkl")
```

### 数据转换

#### to_dict()
```python
def to_dict(self) -> Dict[str, Union[str, int]]
```
将备案转换为字典表示。

**返回：** 包含备案数据的字典

**示例：**
```python
filing_dict = filing.to_dict()
print(filing_dict.keys())
# dict_keys(['cik', 'company', 'form', 'filing_date', 'accession_no', ...])
```

#### from_dict()
```python
@classmethod
def from_dict(cls, data: Dict) -> 'Filing'
```
从字典数据创建 Filing。

**参数：**
- `data`：包含备案信息的字典

**返回：** `Filing` 对象

#### summary()
```python
def summary(self) -> pd.DataFrame
```
获取备案摘要作为 pandas DataFrame。

**返回：** 包含备案信息的 DataFrame

**示例：**
```python
summary_df = filing.summary()
print(summary_df)
```

## 专业备案类

### EntityFiling

具有附加实体特定属性的增强备案类：

```python
from edgar.entity.filings import EntityFiling

# 可用的附加属性：
filing.report_date           # 报告日期
filing.acceptance_datetime   # SEC 接受时间戳
filing.file_number          # SEC 文件编号
filing.items                # 备案项目
filing.size                 # 备案大小（字节）
filing.primary_document     # 主要文档文件名
filing.is_xbrl              # 是否包含 XBRL
filing.is_inline_xbrl       # 是否包含内联 XBRL
```

### 特定表格类

#### TenK, TenQ, TwentyF
年度和季度报告的增强类：

```python
from edgar.company_reports import TenK, TenQ

tenk = filing.obj()  # 对于 10-K 备案返回 TenK

# 增强功能
tenk.financials              # 财务报表
tenk.income_statement        # 直接访问利润表
tenk.balance_sheet          # 直接访问资产负债表
tenk.cash_flow_statement    # 直接访问现金流量表

# 访问特定项目
tenk.items                  # 可用项目列表
tenk["Item 1"]              # 业务描述
tenk["Item 7"]              # MD&A 部分

# 分块文档访问
doc = tenk.doc              # 包含部分的解析文档
```

#### EightK
当前报告的增强类：

```python
from edgar.company_reports import EightK

eightk = filing.obj()       # 对于 8-K 备案返回 EightK
eightk.items               # 重大事件项目
```

#### Form3, Form4, Form5
内幕所有权备案：

```python
from edgar.ownership import Form4

form4 = filing.obj()        # 对于 Form 4 备案返回 Form4
form4.to_html()            # 生成 HTML 表示
```

## 错误处理

```python
try:
    # 访问备案内容
    html = filing.html()
    if html is None:
        print("HTML 内容不可用")

    # 访问 XBRL 数据
    xbrl = filing.xbrl()
    if xbrl is None:
        print("XBRL 数据不可用")

    # 访问财务数据
    financials = filing.financials
    if financials is None:
        print("财务报表不可用")

except Exception as e:
    print(f"处理备案时出错：{e}")
```

## 性能提示

1. **缓存内容** - 如果多次访问，则存储 HTML/文本内容
2. **使用特定数据访问** - 使用 `obj()` 获取结构化数据，而不是解析 HTML
3. **过滤附件** - 使用 `exhibits` 属性而不是过滤所有 `attachments`
4. **检查可用性** - 在访问可选属性之前测试 None

```python
# 高效模式
if filing.financials:
    revenue = filing.financials.income.loc['Revenue']
else:
    # 回退到文本解析
    text = filing.text()
    # 从文本中解析收入
```

## 完整示例

```python
from edgar import get_filings

# 获取最新的 10-K 备案
filings = get_filings(form="10-K", limit=1)
filing = filings[0]

# 基本信息
print(f"公司：{filing.company}")
print(f"表格：{filing.form}")
print(f"备案日期：{filing.filing_date}")
print(f"访问号：{filing.accession_no}")

# 访问结构化数据
tenk = filing.obj()
if tenk.financials:
    print("\n财务数据可用：")
    income = tenk.financials.income
    revenue = income.loc['Revenue'].iloc[0] if 'Revenue' in income.index else None
    if revenue:
        print(f"收入：${revenue/1e9:.1f}B")

# 在备案中搜索
search_results = filing.search("risk factors")
print(f"\n找到 {len(search_results)} 处提及 'risk factors'")

# 访问附件
print(f"\n附件：{len(filing.attachments)}")
print(f"附件：{len(filing.exhibits)}")

# XBRL 分析
xbrl = filing.xbrl()
if xbrl:
    print("\nXBRL 数据可用：")
    statements = xbrl.statements
    balance_sheet = statements.balance_sheet()
    print(f"资产负债表期间：{len(balance_sheet.to_dataframe().columns)-1}")

# 保存以备后用
filing.save("./my_filing.pkl")
```

## 另请参阅

- **[公司 API 参考](company.md)** - 处理公司
- **[备案 API 参考](filings.md)** - 处理备案集合
- **[处理备案指南](../guides/working-with-filing.md)** - 备案操作
- **[提取财务报表](../guides/extract-statements.md)** - 获取财务数据
