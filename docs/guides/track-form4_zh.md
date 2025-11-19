---
title: "使用表格 4 跟踪内幕交易"
description: "使用 edgartools 分析表格 4 申报中内幕交易活动的综合指南"
category: "指南"
difficulty: "中级"
time_required: "20 分钟"
prerequisites: ["安装", "概念/sec-申报"]
related: ["内幕申报", "数据对象"]
keywords: ["表格 4", "内幕交易", "所有权", "交易", "SEC 申报", "董事", "高级职员"]
---

# 使用表格 4 跟踪内幕交易

## 简介

表格 4 申报为内幕交易活动提供了宝贵的见解。当公司内部人士（董事、高级职员或公司 10% 以上股份的实益拥有人）买卖其公司的股票时，他们必须通过表格 4 申报向 SEC 报告这些交易。这些申报可以揭示有关内部人士对其公司未来信心的重要信号。

edgartools 使以编程方式检索、解析和分析表格 4 申报变得容易，让您无需手动操作即可跟踪内幕交易模式。

## 了解表格 4 申报

在深入研究代码之前，了解表格 4 申报包含的内容非常重要：

- **报告人信息**：姓名、与公司的关系（例如，首席执行官、董事）
- **交易详情**：日期、证券类型、股份数量、每股价格
- **交易代码**：表示交易性质的代码（例如，P 表示购买，S 表示出售）
- **所有权信息**：直接或间接所有权，交易后持有的总股份

## 检索表格 4 申报

### 按公司

要检索特定公司的表格 4 申报：

```python
from edgar import Company, get_filings

# 使用 Company 对象
company = Company("AAPL")
form4_filings = company.get_filings(form="4")

# 或使用全局 get_filings
form4_filings = get_filings(form="4", ticker="AAPL")

# 查看最近的申报
recent_filings = form4_filings.head(5)
for filing in recent_filings:
    print(f"日期：{filing.filing_date}，报告人：{filing.reporting_owner_name}")
```

### 按日期范围

要查找特定日期范围内的表格 4 申报：

```python
# 获取从 2024 年 1 月 1 日至今的表格 4 申报
form4_filings = get_filings(
    form="4",
    ticker="MSFT",
    start_date="2024-01-01",
    end_date="2024-07-01"
)

print(f"找到 {len(form4_filings)} 份表格 4 申报")
```

### 按报告人

要关注特定内部人士的活动：

```python
form4_filings = get_filings(form="4", ticker="TSLA")

# 按报告人姓名筛选
musk_filings = form4_filings.filter(reporting_owner_name="Musk Elon")

print(f"找到 {len(musk_filings)} 份由 Elon Musk 提交的表格 4 申报")
```

## 使用表格 4 数据对象

edgartools 提供了一个专门的 `Form4` 数据对象，可以轻松地从这些申报中访问结构化数据：

```python
# 获取特定的表格 4 申报
filing = form4_filings.latest()

# 转换为 Form4 数据对象
form4 = filing.obj()

# 访问基本元数据
print(f"申报日期：{form4.filing_date}")
print(f"报告所有者：{form4.reporting_owner_name}")
print(f"关系：{form4.reporting_owner_relationship}")
print(f"公司：{form4.issuer_name} ({form4.issuer_ticker})")
```

### 访问交易详情

表格 4 申报可以包含多个交易。通过 `transactions` 属性访问它们：

```python
# 检查申报中的所有交易
for i, transaction in enumerate(form4.transactions):
    print(f"\n交易 {i+1}:")
    print(f"日期：{transaction.transaction_date}")
    print(f"类型：{transaction.transaction_code} ({transaction.get_transaction_code_description()})")
    print(f"股份：{transaction.shares}")
    print(f"价格：${transaction.price_per_share:.2f}")
    print(f"价值：${transaction.value:.2f}")
    print(f"直接/间接：{transaction.ownership}")
    print(f"交易后持有的股份：{transaction.shares_owned_following_transaction}")
```

### 了解交易代码

表格 4 交易使用代码来表示不同类型的交易：

```python
# 常见交易代码及其含义
transaction_codes = {
    'P': '公开市场或私人购买证券',
    'S': '公开市场或私人出售证券',
    'A': '授予、奖励或其他收购',
    'D': '向发行人处置（例如，没收、注销）',
    'M': '行使或转换衍生证券',
    'G': '赠与',
    'V': '与发行人的自愿交易'
}

# 检查这是什么类型的交易
for transaction in form4.transactions:
    code = transaction.transaction_code
    description = transaction_codes.get(code, "其他交易类型")
    print(f"交易代码 {code}: {description}")
    print(f"股份：{transaction.shares}")
```

## 分析内幕交易

### 计算净交易股份

计算内部人士是净买入还是净卖出：

```python
# 计算申报中的净交易股份
net_shares = form4.get_net_shares_traded()
if net_shares > 0:
    print(f"内部人士净买入 {net_shares:,} 股")
elif net_shares < 0:
    print(f"内部人士净卖出 {abs(net_shares):,} 股")
else:
    print("内部人士的头寸没有净变化")
```

### 按公司汇总交易

跟踪公司的近期内幕活动：

```python
import pandas as pd
from datetime import datetime, timedelta

# 获取公司过去 90 天的所有表格 4 申报
end_date = datetime.today()
start_date = end_date - timedelta(days=90)

company = Company("NVDA")
recent_form4 = company.get_filings(
    form="4",
    start_date=start_date.strftime("%Y-%m-%d"),
    end_date=end_date.strftime("%Y-%m-%d")
)

# 分析所有申报
transactions_data = []
for filing in recent_form4:
    try:
        form4 = filing.obj()
        net_shares = form4.get_net_shares_traded()
        
        transactions_data.append({
            'date': form4.filing_date,
            'name': form4.reporting_owner_name,
            'relationship': form4.reporting_owner_relationship,
            'net_shares': net_shares,
            'transaction_type': 'BUY' if net_shares > 0 else 'SELL' if net_shares < 0 else 'NEUTRAL'
        })
    except Exception as e:
        print(f"处理申报 {filing.accession_number} 时出错：{e}")

# 创建一个 DataFrame 进行分析
df = pd.DataFrame(transactions_data)
if not df.empty:
    # 按人汇总
    person_summary = df.groupby('name').agg({
        'net_shares': 'sum',
        'date': 'count'
    }).rename(columns={'date': 'num_transactions'}).sort_values('net_shares')
    
    print("\n按人划分的内幕活动：")
    print(person_summary)
    
    # 按交易类型汇总
    type_counts = df['transaction_type'].value_counts()
    print(f"\n交易类型：{dict(type_counts)}")
```

### 跟踪重大交易

识别大额或其他值得注意的交易：

```python
def get_significant_transactions(company_ticker, min_value=1000000, days=180):
    """查找超过特定美元价值的表格 4 交易。"""
    company = Company(company_ticker)
    end_date = datetime.today()
    start_date = end_date - timedelta(days=days)
    
    form4_filings = company.get_filings(
        form="4",
        start_date=start_date.strftime("%Y-%m-%d"),
        end_date=end_date.strftime("%Y-%m-%d")
    )
    
    significant_transactions = []
    for filing in form4_filings:
        try:
            form4 = filing.obj()
            
            for transaction in form4.transactions:
                if transaction.value and transaction.value >= min_value:
                    significant_transactions.append({
                        'date': transaction.transaction_date,
                        'filing_date': form4.filing_date,
                        'name': form4.reporting_owner_name,
                        'relationship': form4.reporting_owner_relationship,
                        'shares': transaction.shares,
                        'price': transaction.price_per_share,
                        'value': transaction.value,
                        'type': transaction.transaction_code,
                        'accession': filing.accession_number
                    })
        except Exception as e:
            print(f"处理申报 {filing.accession_number} 时出错：{e}")
    
    return pd.DataFrame(significant_transactions).sort_values('value', ascending=False)

# 查找公司的重大交易
significant_df = get_significant_transactions("AMZN", min_value=5000000)
print(f"\n找到 {len(significant_df)} 笔重大交易")
if not significant_df.empty:
    print(significant_df.head())
```

## 高级分析技术

### 与股价关联

将内幕交易数据与股价数据相结合以识别模式：

```python
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf  # 您需要安装此软件包

def analyze_insider_vs_price(ticker, days=180):
    """比较内幕交易与股价变动。"""
    # 获取股价数据
    end_date = datetime.today()
    start_date = end_date - timedelta(days=days)
    stock_data = yf.download(ticker, start=start_date, end=end_date)
    
    # 获取内幕交易
    company = Company(ticker)
    form4_filings = company.get_filings(
        form="4",
        start_date=start_date.strftime("%Y-%m-%d"),
        end_date=end_date.strftime("%Y-%m-%d")
    )
    
    # 处理交易
    insider_data = []
    for filing in form4_filings:
        try:
            form4 = filing.obj()
            net_shares = form4.get_net_shares_traded()
            
            if net_shares != 0:  # 只包括实际的买入或卖出
                insider_data.append({
                    'date': pd.to_datetime(form4.filing_date),
                    'net_shares': net_shares,
                    'transaction_type': 'BUY' if net_shares > 0 else 'SELL'
                })
        except Exception as e:
            print(f"处理申报时出错：{e}")
    
    insider_df = pd.DataFrame(insider_data)
    
    # 如果我们没有这两个数据集，则跳过绘图
    if insider_df.empty or stock_data.empty:
        print("分析数据不足")
        return
    
    # 创建一个绘图
    plt.figure(figsize=(12, 6))
    
    # 绘制股价
    plt.plot(stock_data.index, stock_data['Close'], label='股价')
    
    # 标记内幕交易
    for _, row in insider_df.iterrows():
        color = 'green' if row['transaction_type'] == 'BUY' else 'red'
        marker = '^' if row['transaction_type'] == 'BUY' else 'v'
        plt.scatter(row['date'], stock_data.loc[stock_data.index >= row['date']].iloc[0]['Close'], 
                   color=color, s=100, marker=marker)
    
    plt.title(f'{ticker} 股价与内幕交易')
    plt.legend(['股价', '内幕买入', '内幕卖出'])
    plt.grid(True)
    plt.savefig(f'{ticker}_insider_analysis.png')
    plt.close()
    
    return insider_df, stock_data

# 运行分析
analyze_insider_vs_price("MSFT")
```

## 最佳实践和技巧

### 处理交易复杂性

表格 4 申报可能存在需要注意的复杂性：

1.  **多个交易**：单个表格 4 可以包含多个交易
2.  **修订申报**：表格 4/A 申报是对先前申报的修订
3.  **间接所有权**：交易可能涉及通过信托或其他实体的间接所有权
4.  **衍生证券**：一些交易涉及期权、认股权证或其他衍生品

使用谨慎的代码处理这些情况：

```python
def process_form4_safely(filing):
    try:
        # 检查这是否是修订申报
        if filing.form_type == "4/A":
            print(f"这是一份修订申报：{filing.accession_number}")
        
        form4 = filing.obj()
        
        # 处理多个交易
        transaction_count = len(form4.transactions)
        if transaction_count > 1:
            print(f"申报有 {transaction_count} 笔交易")
        
        # 检查间接所有权
        for transaction in form4.transactions:
            if transaction.ownership == "I":  # 间接所有权
                print(f"发现间接所有权交易：{transaction.ownership_nature}")
        
        # 检查衍生证券
        if hasattr(form4, 'derivative_transactions') and form4.derivative_transactions:
            print(f"申报包括 {len(form4.derivative_transactions)} 笔衍生品交易")
            
        return form4
    except Exception as e:
        print(f"处理表格 4 时出错：{e}")
        return None
```

### 性能注意事项

在处理大量表格 4 申报时：

1.  **使用本地存储**：在本地存储申报以避免重复下载
2.  **分批处理**：分批处理申报
3.  **尽早筛选**：在管道的早期应用筛选器以减小数据集的大小

```python
from edgar import enable_local_storage

# 启用本地存储
enable_local_storage("/path/to/storage")

# 分批处理申报
all_filings = get_filings(form="4", year=2024)
batch_size = 100

for i in range(0, len(all_filings), batch_size):
    batch = all_filings[i:i+batch_size]
    print(f"正在处理批次 {i//batch_size + 1} ({len(batch)} 份申报)")
    
    # 处理此批次
    for filing in batch:
        # 您的处理代码在此处
        pass
```

## 结论

使用表格 4 申报跟踪内幕交易可以为了解公司内部人士的情绪提供宝贵的见解。edgartools 使大规模检索、解析和分析这些申报变得容易，让您可以将内幕交易数据整合到您的投资研究或分析工作流程中。

通过了解表格 4 申报的结构并利用 edgartools 的数据对象，您可以有效地提取有关内幕活动的有意义的见解，而无需手动操作。

无论您是跟踪公司高管的交易、监控重大购买或出售，还是将内幕活动与股价变动相关联，edgartools 都为全面的内幕交易分析提供了基础。

## 其他资源

- [SEC 表格 4 指南](https://www.sec.gov/files/form4.pdf)
- [内幕交易法律框架](https://www.sec.gov/Archives/edgar/data/25743/000138713113000737/ex14_02.htm)
- [表格 4 数据对象 API 参考](../data-objects.md)
