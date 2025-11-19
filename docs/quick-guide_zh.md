# 快速指南

| | 代码 |
|---|---|
| 在 Linux/Mac 中设置您的 EDGAR 身份 | `export EDGAR_IDENTITY="email@domain.com"` |
| 在 Windows 中设置您的 EDGAR 身份 | `set EDGAR_IDENTITY="email@domain.com"` |
| 在 Windows Powershell 中设置身份 | `$env:EDGAR_IDENTITY="email@domain.com"` |
| 在 Python 中设置身份 | `set_identity("email@domain.com")` |
| 导入库 | `from edgar import *` |

### 处理申报 📁

#### 🔍 获取申报

| | 代码 |
|---|---|
| 📅 获取年初至今的申报 | `filings = get_filings()` |
| 📊 只获取 XBRL 申报 | `filings = get_filings(index="xbrl")` |
| 📆 获取特定年份的申报 | `filings = get_filings(2020)` |
| 🗓️ 获取特定季度的申报 | `filings = get_filings(2020, 1)` |
| 📚 获取多年的申报 | `filings = get_filings([2020, 2021])` |
| 📈 获取某个年份范围的申报 | `filings = get_filings(year=range(2010, 2020))` |
| 📈 获取刚刚发布的申报 | `filings = get_latest_filings()` |

#### 📄 筛选申报

| | 代码 |
|---|---|
| 📝 按表格类型筛选 | `filings.filter(form="10-K")` |
| 📑 按多个表格筛选 | `filings.filter(form=["10-K", "10-Q"])` |
| 🔄 包括表格修订 | `filings.filter(form="10-K", amendments=True)` |
| 🏢 按 CIK 筛选 | `filings.filter(cik="0000320193")` |
| 🏙️ 按多个 CIK 筛选 | `filings.filter(cik=["0000320193", "1018724"])` |
| 🏷️ 按股票代码筛选 | `filings.filter(ticker="AAPL")` |
| 🏷️🏷️ 按多个股票代码筛选 | `filings.filter(ticker=["AAPL", "MSFT"])` |
| 📅 按特定日期筛选 | `filings.filter(date="2020-01-01")` |
| 📅↔️📅 在日期之间筛选 | `filings.filter(date="2020-01-01:2020-03-01")` |
| 📅⬅️ 在某个日期之前筛选 | `filings.filter(date=":2020-03-01")` |
| 📅➡️ 在某个日期之后筛选 | `filings.filter(date="2020-03-01:")` |
| 🔀 组合多个筛选器 | `filings.filter(form="10-K", date="2020-01-01:", ticker="AAPL")` |

#### 📊 查看和操作申报

| | 代码 |
|---|---|
| ⏭️ 显示下一页申报 | `filings.next()` |
| ⏮️ 显示上一页申报 | `filings.previous()` |
| 🔝 获取前 n 个申报 | `filings.head(20)` |
| 🔚 获取后 n 个申报 | `filings.tail(20)` |
| 🕒 按日期获取最新的 n 个申报 | `filings.latest(20)` |
| 🎲 获取申报的随机样本 | `filings.sample(20)` |
| 🐼 将申报作为 pandas 数据帧获取 | `filings.to_pandas()` |

### 处理申报 📄

#### 🔍 访问和查看申报

| | 代码 |
|---|---|
| 📌 获取单个申报 | `filing = filings[3]` |
| 🔢 按申报编号获取申报 | `filing = get_by_accession_number("0000320193-20-34576")` |
| 🏠 获取申报主页 | `filing.homepage` |
| 🌐 在浏览器中打开申报 | `filing.open()` |
| 🏠 在浏览器中打开主页 | `filing.homepage.open()` |
| 💻 在终端中查看申报 | `filing.view()` |

#### 📊 提取申报内容

| | 代码 |
|---|---|
| 🌐 获取申报的 HTML | `filing.html()` |
| 📊 获取申报的 XBRL | `filing.xbrl()` |
| 📝 将申报作为 markdown 获取 | `filing.markdown()` |
| 📄 获取完整的提交文本 | `filing.full_text_submission()` |
| 🔢 获取并解析申报数据对象 | `filing.obj()` |
| 📑 获取申报头 | `filing.header` |

#### 🔎 在申报内搜索

| | 代码 |
|---|---|
| 🔍 在申报内搜索 | `filing.search("query")` |
| 🔍 使用正则表达式搜索 | `filing.search("pattern", regex=True)` |
| 📊 获取申报部分 | `filing.sections()` |

#### 📎 处理附件

| | 代码 |
|---|---|
| 📁 获取所有申报附件 | `filing.attachments` |
| 📄 获取单个附件 | `attachment = filing.attachments[0]` |
| 🌐 在浏览器中打开附件 | `attachment.open()` |
| ⬇️ 下载附件 | `content = attachment.download()` |

### 处理公司

| | 代码 |
|---|---|
| 按股票代码获取公司 | `company = Company("AAPL")` |
| 按 CIK 获取公司 | `company = Company("0000320193")` |
| 获取公司事实 | `company.get_facts()` |
| 将公司事实作为 pandas 数据帧获取 | `company.get_facts().to_pandas()` |
| 获取公司申报 | `company.get_filings()` |
| 按表格获取公司申报 | `company.get_filings(form="10-K")` |
| 获取最新的 10-Q | `company.latest("10-Q")` |
| 获取最近 5 个 10-Q | `company.get_filings(form="10-Q", 5)` |
| 按申报编号获取公司申报 | `company.get_filing(accession_number="0000320193-21-000139")` |
| 获取公司的财务状况 | `company.get_financials()` |
| 获取公司的资产负债表 | `company.financials.balance_sheet()` |
| 获取公司的损益表 | `company.financials.income_statement()` |
| 获取公司的现金流量表 | `company.financials.cashflow_statement()` |
