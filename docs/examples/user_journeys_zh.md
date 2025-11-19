# 用户旅程：使用 EdgarTools 解决实际问题

本文档展示了金融专业人士、开发人员和研究人员可以使用 EdgarTools 完成的常见工作流程和任务。每个旅程都解决一个特定问题并提供一个简洁的代码示例。

<details>
<summary><H3>1. 公司财务分析</H3> - 分析公司在多个期间的财务状况</summary>

**问题**：需要分析公司在多个期间的财务状况。

```python
from edgar import find

# 获取微软过去 3 年的财务数据
company = find("MSFT")
financials = company.financials()

# 比较多年来的关键指标
revenue = financials.extract("Revenues")
net_income = financials.extract("NetIncomeLoss")

# 创建财务仪表板
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 6))
revenue.plot(kind='bar', ax=ax, position=1, width=0.3, color='blue', alpha=0.7)
net_income.plot(kind='bar', ax=ax, position=0, width=0.3, color='green', alpha=0.7)

ax.set_title('微软财务表现')
ax.legend(['收入', '净利润'])
ax.set_ylabel('美元（百万）')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

<!-- MEDIA PLACEHOLDER: Financial dashboard visualization -->
</details>

<details>
<summary><H3>2. 投资基金研究</H3> - 分析基金持仓并比较份额类别</summary>

**问题**：需要分析基金持仓并比较份额类别。

```python
from edgar import find

# 按股票代码查找基金
fund = find("VFIAX")  # Vanguard 500 指数基金

# 获取基金结构
classes = fund.get_classes()
print(f"基金有 {len(classes)} 个份额类别")

# 获取最新投资组合持仓
portfolio = fund.get_portfolio()

# 按价值显示前 10 大持仓
top_holdings = portfolio.sort_values('value', ascending=False).head(10)
top_holdings
```

<!-- MEDIA PLACEHOLDER: Fund portfolio visualization -->
</details>

<details>
<summary><H3>3. 内幕交易分析</H3> - 监控内幕交易以获取投资信号</summary>

**问题**：监控内幕交易以获取投资信号。

```python
from edgar import find, get_insider_transaction_filings

# 获取特斯拉最近的内幕交易
company = find("TSLA")
insider_filings = company.get_filings(form=[3, 4, 5], limit=20)

# 提取并分析交易
transactions = []
for filing in insider_filings:
    form = obj(filing)
    if hasattr(form, 'transactions') and form.transactions is not None:
        for t in form.transactions:
            transactions.append({
                'date': t.transaction_date,
                'name': form.reporting_owner.name,
                'title': form.reporting_owner.title or 'Unknown',
                'type': t.transaction_code,
                'shares': t.shares,
                'price': t.price_per_share,
                'value': t.shares * t.price_per_share if t.price_per_share else None
            })

# 转换为 DataFrame 并分析
import pandas as pd
tx_df = pd.DataFrame(transactions)

# 按交易类型汇总
tx_df.groupby('type').agg({
    'shares': 'sum',
    'value': 'sum'
}).sort_values('value', ascending=False)
```

<!-- MEDIA PLACEHOLDER: Insider trading visualization -->
</details>

<details>
<summary><H3>4. SEC 备案发现</H3> - 查找跨公司或时间段的特定类型备案</summary>

**问题**：查找跨公司或时间段的特定类型备案。

```python
from edgar import get_filings

# 获取上周所有 8-K 备案（重大事件）
recent_8ks = get_filings(form="8-K", limit=50)

# 过滤以查找提及“收购”的备案
acquisition_filings = []
for filing in recent_8ks:
    text = filing.text()
    if text and "acquisition" in text.lower():
        acquisition_filings.append({
            'company': filing.company_name,
            'date': filing.filing_date,
            'accession_no': filing.accession_no,
            'items': filing.items if hasattr(filing, 'items') else None
        })

# 转换为 DataFrame
import pandas as pd
pd.DataFrame(acquisition_filings)
```

<!-- MEDIA PLACEHOLDER: Filing discovery results -->
</details>

<details>
<summary><H3>5. 财务数据提取</H3> - 提取结构化财务数据用于分析或建模</summary>

**问题**：提取结构化财务数据用于分析或建模。

```python
from edgar import find, obj

# 获取亚马逊最新的 10-Q
company = find("AMZN")
latest_10q = company.get_filings(form="10-Q")[0]
tenq = obj(latest_10q)

# 提取所有财务报表
balance_sheet = tenq.financials.balance_sheet
income_statement = tenq.financials.income_statement
cash_flow = tenq.financials.cash_flow

# 计算关键财务比率
current_ratio = balance_sheet.loc['AssetsCurrent'] / balance_sheet.loc['LiabilitiesCurrent']
debt_to_equity = balance_sheet.loc['Liabilities'] / balance_sheet.loc['StockholdersEquity']
net_margin = income_statement.loc['NetIncomeLoss'] / income_statement.loc['Revenues']

print(f"流动比率：{current_ratio.iloc[0]:.2f}")
print(f"债务股本比：{debt_to_equity.iloc[0]:.2f}")
print(f"净利润率：{net_margin.iloc[0]:.2%}")
```

<!-- MEDIA PLACEHOLDER: Financial ratios dashboard -->
</details>

<details>
<summary><H3>6. 基金持仓分析</H3> - 分析基金持有的股票并跟踪变化</summary>

**问题**：分析基金持有的股票并跟踪变化。

```python
from edgar import find

# 查找一家主要投资管理公司
blackrock = find("BLK")

# 获取其最近的 13F 备案
filings_13f = blackrock.get_filings(form="13F-HR", limit=2)

# 提取最近两个季度的持仓
current_quarter = obj(filings_13f[0])
previous_quarter = obj(filings_13f[1])

# 比较季度持仓
current_holdings = current_quarter.holdings
previous_holdings = previous_quarter.holdings

# 合并以进行比较
import pandas as pd
merged = pd.merge(current_holdings, previous_holdings,
                   on='nameOfIssuer', suffixes=('_current', '_previous'))

# 计算变化
merged['value_change'] = merged['value_current'] - merged['value_previous']
merged['value_change_pct'] = (merged['value_change'] / merged['value_previous']) * 100

# 显示最大的头寸增加
merged.sort_values('value_change', ascending=False).head(10)
```

<!-- MEDIA PLACEHOLDER: Holdings change visualization -->
</details>

<details>
<summary><H3>7. 监管备案监控</H3> - 及时了解受关注公司的新备案</summary>

**问题**：及时了解受关注公司的新备案。

```python
from edgar import find, get_current_filings

# 定义公司观察列表
watchlist = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META']
watchlist_ciks = [find(ticker).cik for ticker in watchlist]

# 获取今天的备案
today_filings = get_current_filings()

# 过滤以仅显示观察列表中的公司备案
watchlist_filings = today_filings[today_filings.cik.isin(watchlist_ciks)]

# 显示备案
watchlist_filings[['company_name', 'form', 'filing_date', 'html_link']]
```

<!-- MEDIA PLACEHOLDER: Filing monitoring dashboard -->
</details>

<details>
<summary><H3>8. AI/LLM 集成</H3> - 从 SEC 备案中获取干净、结构化的文本，用于 AI 分析或 LLM 处理</summary>

**问题**：需要从 SEC 备案中获取干净、结构化的文本，用于 AI 分析或 LLM 处理。

```python
from edgar import find

# 获取 10-K 备案
company = find("NVDA")  # 英伟达
filing = company.get_filings(form="10-K")[0]

# 提取干净、可读的文本（不是原始 HTML）
clean_text = filing.text()

# 在笔记本或终端中查看格式化文本
filing.view()

# 提取特定部分进行有针对性的分析
risk_factors = filing.get_section("Item 1A", "风险因素")

# 将文本分块以适应 LLM 上下文窗口
chunks = filing.chunk_text(chunk_size=4000, overlap=200)

# 使用您喜欢的 LLM 库进行处理
from langchain.llms import OpenAI

llm = OpenAI()
for i, chunk in enumerate(chunks[:3]):  # 以处理前 3 个分块为例
    print(f"分块 {i+1} 的分析：\n")
    response = llm.generate([f"总结此 SEC 备案文本中的关键点：{chunk}"])
    print(response.generations[0][0].text)
    print("\n---\n")
```

<!-- MEDIA PLACEHOLDER: AI/LLM integration visualization -->
</details>
