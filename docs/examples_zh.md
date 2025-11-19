# 使用 EdgarTools 解决实际问题

本文档展示了金融专业人士、开发人员和研究人员可以使用 EdgarTools 完成的常见工作流程和任务。每个旅程都解决一个特定问题并提供简洁的代码示例。

## 1. 公司财务分析

**问题：** 需要分析公司在多个时期的财务状况。

![微软收入趋势](images/MSFT_financial_complex.png)

```python

def get_income_dataframe(ticker:str):
    c = Company(ticker)
    filings = c.get_filings(form="10-K").latest(5)
    xbs = XBRLS.from_filings(filings)
    income_statement = xbs.statements.income_statement()
    income_df = income_statement.to_dataframe()
    return income_df
    

def plot_revenue(ticker:str):
    income_df = get_income_dataframe(ticker)
    
    # 提取财务指标
    net_income = income_df[income_df.concept == "us-gaap_NetIncomeLoss"][income_statement.periods].iloc[0]
    gross_profit = income_df[income_df.concept == "us-gaap_GrossProfit"][income_statement.periods].iloc[0]
    revenue = income_df[income_df.label == "Revenue"][income_statement.periods].iloc[0]
    
    # 将期间转换为财政年度，以便更好地阅读
    periods = [pd.to_datetime(period).strftime('FY%y') for period in income_statement.periods]
    
    # 反转顺序，使最近的年份在最后（从最旧到最新）
    periods = periods[::-1]
    revenue_values = revenue.values[::-1]
    gross_profit_values = gross_profit.values[::-1]
    net_income_values = net_income.values[::-1]
    
    # 创建用于绘图的 DataFrame
    plot_data = pd.DataFrame({
        'Revenue': revenue_values,
        'Gross Profit': gross_profit_values,
        'Net Income': net_income_values
    }, index=periods)
    
    # 转换为十亿，以便更好地阅读
    plot_data = plot_data / 1e9
    
    # 创建图形
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # 将数据绘制为带标记的线条
    plot_data.plot(kind='line', marker='o', ax=ax, linewidth=2.5)
    
    # 格式化 y 轴以显示十亿，保留 1 位小数
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:.1f}B'))
    
    # 添加标签和标题
    ax.set_xlabel('财政年度')
    ax.set_ylabel('十亿美元')
    ax.set_title(f'{c.name} ({ticker}) 财务表现')
    
    # 添加网格以提高可读性
    ax.grid(True, linestyle='--', alpha=0.7)
    
    # 添加来源说明
    plt.figtext(0.5, 0.01, '来源：SEC EDGAR via edgartools', ha='center', fontsize=9)
    
    # 改进布局
    plt.tight_layout(rect=[0, 0.03, 1, 0.97])
    
    return fig
```


## 2. 投资基金研究

**问题：** 需要分析基金持有量并比较股票类别。

```python
from edgar import find

# 按股票代码查找基金
fund = find("VFIAX")  # Vanguard 500 指数基金

# 获取基金结构
classes = fund.get_classes()
print(f"基金有 {len(classes)} 个股票类别")

# 获取最新的投资组合持有量
portfolio = fund.get_portfolio()

# 按价值显示前 10 名持有量
top_holdings = portfolio.sort_values('value', ascending=False).head(10)
top_holdings
```