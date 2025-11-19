# 提取财务报表

了解如何使用 EdgarTools 强大的 XBRL 处理功能从 SEC 备案中提取和处理财务报表。

## 先决条件

- 对财务报表（资产负债表、损益表、现金流量表）有基本了解
- 熟悉 [查找公司](finding-companies.md) 和 [搜索备案](searching-filings.md)

## 快速入门：单期报表

### 获取最新财务报表

获取财务报表最快的方法是使用 Company.financials 属性：

```python
from edgar import Company

# 获取苹果的最新财务数据
company = Company("AAPL")
financials = company.get_financials()

# 访问单个报表
balance_sheet = financials.balance_sheet
income_statement = financials.income_statement()
cash_flow = financials.cashflow_statement()
```


### 替代方法：从特定备案中获取

为了获得更多控制权，可以从特定备案中提取报表：

```python
from edgar import Company

# 获取特定备案
company = Company("AAPL")
filing = company.get_filings(form="10-K").latest()

# 解析 XBRL 数据
xbrl = filing.xbrl()

# 通过用户友好的 API 访问报表
statements = xbrl.statements

# 显示财务报表
balance_sheet = statements.balance_sheet()
income_statement = statements.income_statement()
cash_flow = statements.cashflow_statement()

print(balance_sheet)  # 格式丰富的输出
```

### 增强的维度显示

EdgarTools 现在在财务报表中自动显示丰富的维度分部数据（如果可用）：

```python
# 获取微软的损益表 - 现在显示产品/服务细分
company = Company("MSFT")
xbrl = company.get_filings(form="10-K").latest().xbrl()
income_stmt = xbrl.statements.income_statement()

print(income_stmt)
# 输出显示汇总收入和详细细分：
# - 产品收入：639 亿美元
# - 服务收入：2178 亿美元
# - 业务分部详细信息（LinkedIn：178 亿美元，游戏：235 亿美元等）
```

**控制维度显示：**

```python
# 默认行为 - 包含维度分部数据
df_enhanced = income_stmt.to_dataframe()  # 微软有 48 行
print(f"增强视图：{len(df_enhanced)} 行")

# 传统视图 - 排除维度数据
df_traditional = income_stmt.to_dataframe(include_dimensions=False)  # 21 行
print(f"传统视图：{len(df_traditional)} 行")
```

**哪些内容得到增强：**
- 产品/服务收入细分
- 地理分部数据  
- 业务部门财务详细信息
- 任何 ProductOrServiceAxis 维度事实

此增强功能自动适用于在 XBRL 备案中提供分部数据的公司，包括微软、苹果、亚马逊、谷歌等。

## 标准化财务数据访问

### 简单指标提取（新功能！)

获取关键财务指标最简单的方法是使用新的标准化访问器方法：

```python
from edgar import Company

# 获取公司的财务数据
company = Company("AAPL")
financials = company.get_financials()

# 直接提取关键指标 - 这些指标适用于所有公司！
revenue = financials.get_revenue()
net_income = financials.get_net_income()
total_assets = financials.get_total_assets()

print(f"收入：${revenue:,.0f}")
print(f"净利润：${net_income:,.0f}")
print(f"总资产：${total_assets:,.0f}")
```

这个简单的 API 适用于所有公司，无论其自定义 XBRL 概念如何！

### 可用的标准化方法

所有方法都通过 `period_offset` 参数支持历史数据：

```python
# 损益表指标
revenue_current = financials.get_revenue()           # 当前期间
revenue_previous = financials.get_revenue(1)        # 上一期间
net_income = financials.get_net_income()

# 资产负债表指标  
total_assets = financials.get_total_assets()
total_liabilities = financials.get_total_liabilities()
stockholders_equity = financials.get_stockholders_equity()
current_assets = financials.get_current_assets()
current_liabilities = financials.get_current_liabilities()

# 现金流量指标
operating_cash_flow = financials.get_operating_cash_flow()
capital_expenditures = financials.get_capital_expenditures()
free_cash_flow = financials.get_free_cash_flow()    # 自动计算
```

### 综合财务分析

通过自动比率计算一次性获取所有关键指标：

```python
# 获取综合指标字典
metrics = financials.get_financial_metrics()

# 所有标准指标均可用
print(f"收入：${metrics['revenue']:,.0f}")
print(f"净利润：${metrics['net_income']:,.0f}")
print(f"总资产：${metrics['total_assets']:,.0f}")

# 加上计算出的比率
print(f"流动比率：{metrics['current_ratio']:.2f}")
print(f"资产负债率：{metrics['debt_to_assets']:.2f}")
print(f"自由现金流：${metrics['free_cash_flow']:,.0f}")
```

### 跨公司分析变得简单

现在比较多家公司变得轻而易举：

```python
companies = ["AAPL", "MSFT", "GOOGL", "AMZN", "META"]

print("公司\t\t收入\t\t净利润\t总资产")
print("-" * 60)

for ticker in companies:
    company = Company(ticker)
    financials = company.get_financials()
    
    if financials:
        revenue = financials.get_revenue()
        net_income = financials.get_net_income()
        total_assets = financials.get_total_assets()
        
        print(f"{ticker}\t\t${revenue/1e9:.1f}B\t\t${net_income/1e9:.1f}B\t\t${total_assets/1e9:.1f}B")
```

### 特斯拉自定义概念 - 没问题！

标准化方法自动处理具有自定义概念的公司，例如特斯拉：

```python
# 即使对于使用非标准 XBRL 概念的公司也有效
tesla = Company("TSLA")
tsla_financials = tesla.get_financials()

# 尽管特斯拉有自定义概念，这些方法仍然有效
tsla_revenue = tsla_financials.get_revenue()
tsla_net_income = tsla_financials.get_net_income()

print(f"特斯拉收入：${tsla_revenue:,.0f}")
print(f"特斯拉净利润：${tsla_net_income:,.0f}")
```

### 增长分析与历史数据

使用 `period_offset` 参数计算增长率：

```python
# 获取当前和上一年的数据
current_revenue = financials.get_revenue(0)    # 当前期间
previous_revenue = financials.get_revenue(1)   # 上一期间

if current_revenue and previous_revenue:
    growth_rate = (current_revenue - previous_revenue) / previous_revenue * 100
    print(f"收入增长：{growth_rate:.1f}%")

# 相同的模式适用于任何指标
current_ni = financials.get_net_income(0)
previous_ni = financials.get_net_income(1)

if current_ni and previous_ni:
    ni_growth = (current_ni - previous_ni) / previous_ni * 100
    print(f"净利润增长：{ni_growth:.1f}%")
```

## 多期分析

### 方法 1：使用 MultiFinancials

获取多年财务数据以进行趋势分析：

```python
from edgar import Company, MultiFinancials

# 获取多年的 10-K 备案
company = Company("AAPL")
filings = company.get_filings(form="10-K").head(3)  # 最近 3 份年度报告

# 创建多期财务数据
multi_financials = MultiFinancials.extract(filings)

# 访问跨多年的报表
balance_sheet = multi_financials.balance_sheet()
income_statement = multi_financials.income_statement()
cash_flow = multi_financials.cashflow_statement()

print("多年损益表：")
print(income_statement)
```

### 方法 2：使用 XBRL 拼接

对于具有智能期间匹配功能的更高级多期分析：

```python
from edgar import Company
from edgar.xbrl import XBRLS

# 获取多个备案以进行趋势分析
company = Company("AAPL")
filings = company.get_filings(form="10-K").head(3)

# 创建跨多个备案的拼接视图
xbrls = XBRLS.from_filings(filings)

# 访问拼接报表
stitched_statements = xbrls.statements

# 显示具有智能期间选择功能的多期报表
income_trend = stitched_statements.income_statement()
balance_sheet_trend = stitched_statements.balance_sheet()
cashflow_trend = stitched_statements.cashflow_flow_statement()

print("三年收入趋势：")
revenue_trend = income_trend.to_dataframe()
revenue_row = revenue_trend.loc[revenue_trend['label'] == 'Revenue']
print(revenue_row)
```

**拼接中的维度数据：**

默认情况下，拼接使用传统的报表结构以实现性能和兼容性：

```python
# 默认拼接 - 传统结构，用于多期一致性
income_stmt = xbrls.render_statement("IncomeStatement")  # 清晰、集中的视图

# 如果需要，在拼接中启用维度数据（高级用法）
income_stmt_detailed = xbrls.render_statement("IncomeStatement", include_dimensions=True)
# 注意：如果并非所有期间都具有一致的维度覆盖，可能会导致数据丢失
```

**何时使用：**
- **传统拼接**（默认）：最适合趋势分析、比率和跨期比较
- **维度拼接**：当您特别需要跨期间的分部数据并且知道数据一致时使用

## 处理单个报表

### 资产负债表分析

```python
# 获取资产负债表
balance_sheet = statements.balance_sheet()

# 转换为 DataFrame 进行分析
bs_df = balance_sheet.to_dataframe()

# 提取关键资产负债表项目
total_assets = bs_df[bs_df['label'] == '总资产']
total_liabilities = bs_df[bs_df['label'] == '总负债']
shareholders_equity = bs_df[bs_df['label'] == "股东权益总额"]

print("资产负债表摘要：")
print(f"总资产：${total_assets.iloc[0, -1]/1e9:.1f}B")
print(f"总负债：${total_liabilities.iloc[0, -1]/1e9:.1f}B")
print(f"股东权益：${shareholders_equity.iloc[0, -1]/1e9:.1f}B")

# 计算资产负债率
debt_to_equity = total_liabilities.iloc[0, -1] / shareholders_equity.iloc[0, -1]
print(f"资产负债率：{debt_to_equity:.2f}")
```

### 损益表分析

```python
# 获取损益表
income_statement = statements.income_statement()

# 转换为 DataFrame
is_df = income_statement.to_dataframe()

# 提取关键损益表项目
revenue = is_df[is_df['label'] == '收入']
gross_profit = is_df[is_df['label'] == '毛利润']
operating_income = is_df[is_df['label'] == '营业收入']
net_income = is_df[is_df['label'] == '净利润']

print("损益表分析：")
print(f"收入：${revenue.iloc[0, -1]/1e9:.1f}B")
print(f"毛利润：${gross_profit.iloc[0, -1]/1e9:.1f}B")
print(f"营业收入：${operating_income.iloc[0, -1]/1e9:.1f}B")
print(f"净利润：${net_income.iloc[0, -1]/1e9:.1f}B")

# 计算利润率
gross_margin = (gross_profit.iloc[0, -1] / revenue.iloc[0, -1]) * 100
operating_margin = (operating_income.iloc[0, -1] / revenue.iloc[0, -1]) * 100
net_margin = (net_income.iloc[0, -1] / revenue.iloc[0, -1]) * 100

print(f"\n利润率分析：")
print(f"毛利率：{gross_margin:.1f}%")
print(f"营业利润率：{operating_margin:.1f}%")
print(f"净利润率：{net_margin:.1f}%")
```

### 现金流量分析

```python
# 获取现金流量表
cash_flow = statements.cashflow_statement()

# 转换为 DataFrame
cf_df = cash_flow.to_dataframe()

# 提取现金流量组成部分
operating_cf = cf_df[cf_df['label'] == '经营活动产生的现金净额']
investing_cf = cf_df[cf_df['label'] == '投资活动产生的现金净额']
financing_cf = cf_df[cf_df['label'] == '筹资活动产生的现金净额']

print("现金流量分析：")
print(f"经营现金流：${operating_cf.iloc[0, -1]/1e9:.1f}B")
print(f"投资现金流：${investing_cf.iloc[0, -1]/1e9:.1f}B")
print(f"筹资现金流：${financing_cf.iloc[0, -1]/1e9:.1f}B")

# 计算自由现金流（经营现金流 - 资本支出）
capex = cf_df[cf_df['label'].str.contains('资本支出', case=False, na=False)]
if not capex.empty:
    free_cash_flow = operating_cf.iloc[0, -1] + capex.iloc[0, -1]  # 资本支出通常为负
    print(f"自由现金流：${free_cash_flow/1e9:.1f}B")
```

## 高级报表自定义

### 期间视图和格式

```python
# 获取损益表的可用期间视图
period_views = statements.get_period_views("IncomeStatement")
print("可用期间视图：")
for view in period_views:
    print(f"- {view['name']}: {view['description']}")

# 使用特定期间视图渲染
annual_comparison = statements.income_statement(period_view="年度比较")
quarterly_comparison = statements.income_statement(period_view="季度比较")

# 显示持续期间的完整日期范围
income_with_dates = statements.income_statement(show_date_range=True)

print("带日期范围的损益表：")
print(income_with_dates)
```

### 标准化与公司特定标签

```python
# 使用标准化标签进行跨公司比较（默认）
standardized = statements.income_statement(standard=True)

# 使用备案中报告的公司特定标签
company_specific = statements.income_statement(standard=False)

print("标准化标签：")
print(standardized.to_dataframe()['label'].head(10))

print("\n公司特定标签：")
print(company_specific.to_dataframe()['label'].head(10))
```

## 跨公司分析

### 比较多家公司（已更新为新 API！)

```python
import pandas as pd

def get_key_metrics(ticker):
    """使用新的标准化方法提取公司的关键财务指标。"""
    try:
        company = Company(ticker)
        financials = company.get_financials()
        
        if not financials:
            return None
            
        # 使用新的标准化访问器方法 - 简单得多！
        return {
            'ticker': ticker,
            'revenue': financials.get_revenue(),
            'net_income': financials.get_net_income(),
            'total_assets': financials.get_total_assets(),
            'operating_cf': financials.get_operating_cash_flow(),
            'free_cf': financials.get_free_cash_flow()
        }
    except Exception as e:
        print(f"处理 {ticker} 时出错：{e}")
        return None

# 分析多家公司
tech_companies = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META']
metrics = []

for ticker in tech_companies:
    result = get_key_metrics(ticker)
    if result:
        metrics.append(result)

# 创建比较 DataFrame
comparison_df = pd.DataFrame(metrics)

# 转换为十亿并计算比率
comparison_df['revenue_b'] = comparison_df['revenue'] / 1e9
comparison_df['net_income_b'] = comparison_df['net_income'] / 1e9
comparison_df['net_margin'] = (comparison_df['net_income'] / comparison_df['revenue']) * 100
comparison_df['roa'] = (comparison_df['net_income'] / comparison_df['total_assets']) * 100

print("科技巨头比较：")
print(comparison_df[['ticker', 'revenue_b', 'net_income_b', 'net_margin', 'roa']].round(1))
```

新的标准化方法使跨公司分析更加可靠且易于实现！

## 高级 XBRL 功能

### 访问原始 XBRL 事实

```python
# 访问事实 API 以获取详细的 XBRL 数据
facts = xbrl.facts

# 按概念查询事实
revenue_facts = facts.query().by_concept('收入').to_dataframe()
print("所有期间的收入事实：")
print(revenue_facts[['concept', 'label', 'period', 'value']])

# 搜索特定概念
earnings_facts = facts.search_facts("每股收益")
print("与 EPS 相关的事实：")
print(earnings_facts[['concept', 'label', 'value']])

# 按报表类型获取事实
balance_sheet_facts = facts.query().by_statement_type('资产负债表').to_dataframe()
print(f"找到 {len(balance_sheet_facts)} 个资产负债表事实")
```

### 时间序列分析

```python
# 获取特定概念的时间序列数据
revenue_series = facts.time_series('收入')
net_income_series = facts.time_series('净利润')

print("收入时间序列：")
print(revenue_series)

# 转换为 DataFrame 进行分析
import pandas as pd
ts_df = pd.DataFrame({
    'revenue': revenue_series,
    'net_income': net_income_series
})

# 计算增长率
ts_df['revenue_growth'] = ts_df['revenue'].pct_change() * 100
ts_df['income_growth'] = ts_df['net_income'].pct_change() * 100

print("增长分析：")
print(ts_df[['revenue_growth', 'income_growth']].round(1))
```

### 维度分析

```python
# 按维度查询事实（如果可用）
segment_facts = facts.query().by_dimension('分部').to_dataframe()
if not segment_facts.empty:
    print("分部特定财务数据：")
    print(segment_facts[['concept', 'label', 'dimension_value', 'value']].head())

# 按地理维度获取事实
geographic_facts = facts.query().by_dimension('地理').to_dataframe()
if not geographic_facts.empty:
    print("地理细分：")
    print(geographic_facts[['concept', 'dimension_value', 'value']].head())
```

## 导出和集成

### 导出为不同格式

```python
# 将报表导出为各种格式
income_statement = statements.income_statement()

# 导出为 pandas DataFrame
df = income_statement.to_dataframe()

# 导出为 markdown
markdown_text = income_statement.render().to_markdown()

# 保存为 CSV
df.to_csv('apple_income_statement.csv', index=False)

# 将 markdown 保存到文件
with open('apple_income_statement.md', 'w') as f:
    f.write(markdown_text)

print("报表已导出为 CSV 和 Markdown")
```

### 与分析库集成

```python
import matplotlib.pyplot as plt
import seaborn as sns

# 获取多期数据
filings = company.get_filings(form="10-K").head(5)
multi_financials = MultiFinancials.extract(filings)
income_df = multi_financials.income.to_dataframe()

# 提取收入数据用于绘图
revenue_data = income_df[income_df['label'] == '收入'].iloc[0, 1:].astype(float)
periods = revenue_data.index

# 创建可视化
plt.figure(figsize=(10, 6))
plt.plot(periods, revenue_data / 1e9, marker='o', linewidth=2)
plt.title('苹果收入趋势（5 年）')
plt.xlabel('期间')
plt.ylabel('收入（十亿美元）')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 计算同比增长
revenue_growth = revenue_data.pct_change() * 100
print("同比增长：")
for period, growth in revenue_growth.dropna().items():
    print(f"{period}: {growth:.1f}%")
```

## 性能优化

### 高效的多公司分析

```python
# 高效的批量处理
def batch_analyze_companies(tickers, max_workers=5):
    """高效分析多家公司。"""
    from concurrent.futures import ThreadPoolExecutor
    
    def analyze_single(ticker):
        try:
            company = Company(ticker)
            financials = company.financials
            return {
                'ticker': ticker,
                'revenue': financials.income.loc['收入'].iloc[0],
                'assets': financials.balance_sheet.loc['总资产'].iloc[0]
            }
        except Exception as e:
            return {'ticker': ticker, 'error': str(e)}
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(analyze_single, tickers))
    
    return [r for r in results if 'error' not in r]

# 高效分析标准普尔 100 指数公司
sp100_sample = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'TSLA', 'NVDA', 'JPM']
results = batch_analyze_companies(sp100_sample)

comparison_df = pd.DataFrame(results)
print("批量分析结果：")
print(comparison_df.head())
```

### 缓存以进行重复分析

```python
# 缓存 XBRL 数据以供重复使用
company = Company("AAPL")
filing = company.get_filings(form="10-K").latest()

# 解析一次，多次使用
xbrl = filing.xbrl()

# 对相同数据执行不同的分析
balance_sheet = xbrl.statements.balance_sheet()
income_statement = xbrl.statements.income_statement()
cash_flow = xbrl.statements.cashflow_statement()

# 访问事实以进行自定义查询
facts = xbrl.facts
revenue_facts = facts.query().by_concept('收入').to_dataframe()
margin_facts = facts.search_facts("利润率")
```

## 常见模式和最佳实践

### 稳健的财务指标提取

```python
def safe_extract_metric(statement_df, label, column=-1, default=None):
    """从财务报表 DataFrame 中安全提取指标。"""
    try:
        rows = statement_df[statement_df['label'].str.contains(label, case=False, na=False)]
        if not rows.empty:
            return rows.iloc[0, column]
        return default
    except Exception:
        return default

# 用于稳健的指标提取
income_df = statements.income_statement().to_dataframe()

revenue = safe_extract_metric(income_df, '收入')
net_income = safe_extract_metric(income_df, '净利润')
operating_income = safe_extract_metric(income_df, '营业收入')

if revenue and net_income:
    net_margin = (net_income / revenue) * 100
    print(f"净利润率：{net_margin:.1f}%")
```

### 处理缺失或不一致的数据

```python
def get_financial_metrics(company_ticker):
    """获取具有错误处理功能的财务指标。"""
    try:
        company = Company(company_ticker)
        financials = company.financials
        
        metrics = {}
        
        # 尝试获取损益表指标
        try:
            income = financials.income
            metrics['revenue'] = income.loc['收入'].iloc[0] if '收入' in income.index else None
            metrics['net_income'] = income.loc['净利润'].iloc[0] if '净利润' in income.index else None
        except Exception as e:
            print(f"公司 {company_ticker} 的损益表错误：{e}")
        
        # 尝试获取资产负债表指标
        try:
            balance_sheet = financials.balance_sheet
            metrics['total_assets'] = balance_sheet.loc['总资产'].iloc[0] if '总资产' in balance_sheet.index else None
        except Exception as e:
            print(f"公司 {company_ticker} 的资产负债表错误：{e}")
        
        return metrics
        
    except Exception as e:
        print(f"公司 {company_ticker} 错误：{e}")
        return {}

# 使用各种公司进行测试
test_companies = ['AAPL', 'INVALID_TICKER', 'MSFT']
for ticker in test_companies:
    metrics = get_financial_metrics(ticker)
    if metrics:
        print(f"{ticker}: {metrics}")
```

## 常见问题故障排除

### 报表不可用

```python
# 检查哪些报表可用
try:
    statements = xbrl.statements
    available_statements = statements.available_statements()
    print(f"可用报表：{available_statements}")
    
    # 尝试替代报表访问
    if '损益表' in available_statements:
        income = statements.income_statement()
    elif '综合收益' in available_statements:
        income = statements['综合收益']
    else:
        print("没有可用的损益表")
        
except Exception as e:
    print(f"访问报表时出错：{e}")
```

### 期间选择问题

```python
# 检查可用期间
reporting_periods = xbrl.reporting_periods
print("可用报告期间：")
for period in reporting_periods[:5]:  # 显示前 5 个
    print(f"- {period['date']} ({period['type']}): {period.get('duration', '不适用')} 天")

# 处理季度与年度期间
if any(p.get('duration', 0) < 120 for p in reporting_periods):
    print("检测到季度期间")
    quarterly_income = statements.income_statement(period_view="季度比较")
else:
    print("仅限年度期间")
    annual_income = statements.income_statement(period_view="年度比较")
```

## 后续步骤

现在您可以提取财务报表了，接下来探索这些高级主题：

- **[查询 XBRL 数据](../xbrl-querying.md)** - 高级 XBRL 事实查询和分析
- 
## 相关文档

- **[从备案中获取 XBRL](../getting-xbrl.md)** - 原始 XBRL 文档
- **[公司财务](../company-financials.md)** - 公司财务 API
- **[XBRL API 参考](../api/xbrl.md)** - 完整的 XBRL 类文档
