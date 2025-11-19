# 公司子集

`edgar.reference.company_subsets` 模块提供了强大而灵活的工具，用于从 SEC 参考数据中创建公司子集。这对于研究、分析、教育目的和需要特定公司组的机器学习任务特别有用。

## 主要功能

- **基于交易所的选择**: 按纽约证券交易所 (NYSE)、纳斯达克 (NASDAQ)、场外交易 (OTC)、芝加哥期权交易所 (CBOE) 筛选
- **基于受欢迎程度的选择**: 获取热门股票、超大市值公司等
- **抽样功能**: 随机抽样、分层抽样、前 N 名选择
- **筛选和组合工具**: 包含/排除特定公司，组合集合
- **流畅接口**: 链式操作，实现可读、灵活的子集创建
- **一致输出**: 所有函数返回带有 `['cik', 'ticker', 'name', 'exchange']` 列的标准化 DataFrame

## 快速开始

```python
from edgar.reference.company_subsets import (
    CompanySubset, 
    get_companies_by_exchanges,
    get_popular_companies,
    get_random_sample
)

# 简单的基于交易所的选择
nyse_companies = get_companies_by_exchanges('NYSE')
print(f"找到 {len(nyse_companies)} 家纽约证券交易所公司")

# 获取热门公司
popular = get_popular_companies()
print(f"找到 {len(popular)} 家热门公司")

# 随机抽样
random_100 = get_random_sample(n=100, random_state=42)
print(f"抽样 {len(random_100)} 家随机公司")
```

## CompanySubset 的流畅接口

`CompanySubset` 类提供了一个强大的流畅接口，用于构建复杂的公司选择：

```python
from edgar.reference.company_subsets import CompanySubset, PopularityTier

# 使用方法链进行复杂选择
companies = (CompanySubset()
             .from_exchange(['NYSE', 'Nasdaq'])        # 仅限主要交易所
             .exclude_tickers(['JPM', 'GS', 'C'])      # 排除部分金融公司
             .sample(50, random_state=42)              # 随机抽取样本
             .get())                                   # 获取 DataFrame

print(f"Selected {len(companies)} companies")
print(companies.head())

# 热门科技公司
tech_subset = (CompanySubset()
               .from_popular(PopularityTier.POPULAR)   # 热门公司
               .filter_by(lambda df: df['name'].str.contains('tech|software|computer', case=False))
               .top(20, by='ticker')                   # 按字母顺序取前 20 名
               .get())
```

## 核心功能

### 基于交易所的选择

按证券交易所筛选公司：

```python
from edgar.reference.company_subsets import get_companies_by_exchanges

# 单一交易所
nyse_companies = get_companies_by_exchanges('NYSE')
nasdaq_companies = get_companies_by_exchanges('Nasdaq')

# 多个交易所
major_exchanges = get_companies_by_exchanges(['NYSE', 'Nasdaq'])
all_exchanges = get_companies_by_exchanges(['NYSE', 'Nasdaq', 'OTC', 'CBOE'])

print(f"NYSE: {len(nyse_companies)} companies")
print(f"NASDAQ: {len(nasdaq_companies)} companies")
print(f"Major exchanges: {len(major_exchanges)} companies")
```

### 热门公司

访问精选的流行和知名公司列表：

```python
from edgar.reference.company_subsets import get_popular_companies, PopularityTier

# 所有热门公司
all_popular = get_popular_companies()

# 按热门程度分层
mega_cap = get_popular_companies(PopularityTier.MEGA_CAP)      # 前 10 名
popular = get_popular_companies(PopularityTier.POPULAR)        # 前 50 名
mainstream = get_popular_companies(PopularityTier.MAINSTREAM)  # 前 100 名
emerging = get_popular_companies(PopularityTier.EMERGING)      # 所有可用

print(f"Mega cap: {len(mega_cap)} companies")
print(f"Popular: {len(popular)} companies")
print(f"All popular: {len(all_popular)} companies")
```

### 抽样方法

从大型数据集中创建代表性样本：

```python
from edgar.reference.company_subsets import (
    get_random_sample,
    get_stratified_sample,
    get_top_companies_by_metric
)

# 随机抽样
random_sample = get_random_sample(n=200, random_state=42)

# 分层抽样（保持交易所比例）
stratified_sample = get_stratified_sample(
    n=100,
    stratify_by='exchange',
    random_state=42
)

# 按指标（字母顺序）排名前的公司
top_alphabetical = get_top_companies_by_metric(
    n=50,
    metric='name',
    ascending=True
)

# 从特定子集中抽样
nyse_random = get_random_sample(
    get_companies_by_exchanges('NYSE'),
    n=100,
    random_state=42
)
```

## 筛选和组合

### 包含/排除特定公司

```python
from edgar.reference.company_subsets import filter_companies, exclude_companies

all_companies = get_all_companies()

# 包含特定股票代码（FAANG 公司）
faang = filter_companies(
    all_companies,
    ticker_list=['META', 'AAPL', 'AMZN', 'NFLX', 'GOOGL']
)

# 包含名称中包含特定文本的公司
tech_companies = filter_companies(
    all_companies,
    name_contains='Technology'
)

# 包含特定 CIK
specific_companies = filter_companies(
    all_companies,
    cik_list=[320193, 1018724, 1652044]  # 苹果、亚马逊、谷歌
)

# 排除金融公司（简化示例）
non_financial = exclude_companies(
    all_companies,
    ticker_list=['JPM', 'GS', 'C', 'BAC', 'WFC']
)

# 排除名称中包含“Corp”的公司
non_corp = exclude_companies(
    all_companies,
    name_contains='Corp'
)
```

### 自定义筛选

应用自定义筛选逻辑：

```python
from edgar.reference.company_subsets import filter_companies

# 自定义筛选函数
def large_company_filter(df):
    """筛选名称较长的公司（作为大型公司的代理）。"""
    return df[df['name'].str.len() > 20]

# 应用自定义筛选
large_companies = filter_companies(
    get_companies_by_exchanges('NYSE'),
    custom_filter=large_company_filter
)

# 使用 lambda 进行简单筛选
short_tickers = filter_companies(
    get_popular_companies(),
    custom_filter=lambda df: df[df['ticker'].str.len() <= 4]
)
```

### 组合和交叉集合

```python
from edgar.reference.company_subsets import combine_company_sets, intersect_company_sets

# 获取不同的公司集合
nyse_companies = get_companies_by_exchanges('NYSE')
popular_companies = get_popular_companies()
tech_companies = filter_companies(get_all_companies(), name_contains='Tech')

# 并集：组合多个集合（删除重复项）
combined = combine_company_sets([nyse_companies, popular_companies, tech_companies])

# 交集：查找所有集合中存在的公司
nyse_popular = intersect_company_sets([nyse_companies, popular_companies])
popular_tech = intersect_company_sets([popular_companies, tech_companies])

print(f"组合：{len(combined)} 家公司")
print(f"纽约证券交易所 + 热门公司交集：{len(nyse_popular)} 家公司")
print(f"热门公司 + 科技公司交集：{len(popular_tech)} 家公司")
```

## 便捷函数

预定义函数，用于常见的公司分组：

```python
from edgar.reference.company_subsets import (
    get_faang_companies,
    get_tech_giants, 
    get_dow_jones_sample
)

# FAANG 公司 (Meta, Apple, Amazon, Netflix, Google)
faang = get_faang_companies()

# 主要科技公司
tech_giants = get_tech_giants()

# 道琼斯工业平均指数样本
dow_sample = get_dow_jones_sample()

print(f"FAANG: {len(faang)} 家公司")
print(f"科技巨头: {len(tech_giants)} 家公司") 
print(f"道琼斯样本: {len(dow_sample)} 家公司")

# 显示公司
print("
FAANG 公司:")
for _, company in faang.iterrows():
    print(f"  {company['ticker']}: {company['name']}")
```

## 高级示例

### 研究数据集创建

创建一个平衡的研究数据集：

```python
from edgar.reference.company_subsets import CompanySubset, PopularityTier

# 创建包含不同层级公司的研究数据集
research_dataset = []

# 获取 20 家特大市值公司
mega_cap = (CompanySubset()
           .from_popular(PopularityTier.MEGA_CAP)
           .sample(20, random_state=42)
           .get())

# 获取 30 家热门中等市值公司  
mid_tier = (CompanySubset()
           .from_popular(PopularityTier.POPULAR)
           .exclude_tickers(mega_cap['ticker'].tolist())  # 避免重叠
           .sample(30, random_state=42)
           .get())

# 从主要交易所随机获取 50 家公司
random_companies = (CompanySubset()
                    .from_exchange(['NYSE', 'Nasdaq'])
                    .exclude_tickers(mega_cap['ticker'].tolist() + mid_tier['ticker'].tolist())
                    .sample(50, random_state=42)
                    .get())

# 合并所有公司以获得最终研究集
research_companies = combine_company_sets([mega_cap, mid_tier, random_companies])
print(f"研究数据集: {len(research_companies)} 家公司")

# 分析构成
exchange_dist = research_companies['exchange'].value_counts()
print("
交易所分布:")
print(exchange_dist)
```

### 基于行业的分析

创建以行业为重点的子集：

```python
# 创建基于行业的子集（使用名称模式的简化方法）
sectors = {
    'technology': ['tech', 'software', 'computer', 'digital'],
    'financial': ['bank', 'financial', 'insurance', 'capital'],
    'healthcare': ['health', 'medical', 'pharma', 'bio'],
    'energy': ['energy', 'oil', 'gas', 'power'],
    'retail': ['retail', 'store', 'market', 'shop']
}

sector_companies = {}
all_companies = get_companies_by_exchanges(['NYSE', 'Nasdaq'])

for sector, keywords in sectors.items():
    # 为所有关键词创建模式
    pattern = '|'.join(keywords)
    
    sector_subset = filter_companies(
        all_companies,
        custom_filter=lambda df, p=pattern: df[df['name'].str.contains(p, case=False)]
    )
    
    sector_companies[sector] = sector_subset
    print(f"{sector.title()}: {len(sector_subset)} 家公司")

# 从每个行业获取前 10 名进行分析
analysis_set = []
for sector, companies in sector_companies.items():
    top_10 = get_top_companies_by_metric(companies, n=10, metric='ticker')
    analysis_set.append(top_10)

final_analysis_set = combine_company_sets(analysis_set)
print(f"
最终分析集: 跨 {len(final_analysis_set)} 个行业的公司")
```

### 机器学习数据集准备

为机器学习训练准备平衡数据集：

```python
from edgar.reference.company_subsets import get_stratified_sample

# 创建分层的训练/测试集划分
all_popular = get_popular_companies()

# 训练集（70% 的数据，按交易所分层）
training_companies = get_stratified_sample(
    all_popular,
    n=int(len(all_popular) * 0.7),
    stratify_by='exchange',
    random_state=42
)

# 测试集（剩余公司）  
test_companies = all_popular[~all_popular['cik'].isin(training_companies['cik'])]

print(f"训练集: {len(training_companies)} 家公司")
print(f"测试集: {len(test_companies)} 家公司")

# 验证分层是否成功
print("
训练集交易所分布:")
print(training_companies['exchange'].value_counts(normalize=True))

print("
测试集交易所分布:")  
print(test_companies['exchange'].value_counts(normalize=True))
```

## 数据结构

所有函数都返回一个标准化的 pandas DataFrame，包含以下列：

- **`cik`** (int): SEC 中央索引密钥 - 唯一的公司标识符
- **`ticker`** (str): 股票代码（例如，'AAPL'，'MSFT'）
- **`name`** (str): 公司官方名称
- **`exchange`** (str): 证券交易所（'NYSE'，'Nasdaq'，'OTC'，'CBOE' 等）

```python
# 示例输出结构
companies = get_random_sample(5)
print(companies)

#        cik ticker                     name exchange
# 0   320193   AAPL             Apple Inc.   Nasdaq
# 1  1018724   AMZN        Amazon.com, Inc.   Nasdaq
# 2  1652044  GOOGL          Alphabet Inc.   Nasdaq
# 3   789019   MSFT  Microsoft Corporation   Nasdaq
# 4  1326801   META     Meta Platforms, Inc   Nasdaq
```

## 错误处理

该模块包含强大的错误处理和日志记录功能：

```python
# 函数会优雅地处理错误并返回空的 DataFrame
empty_result = get_companies_by_exchanges('INVALID_EXCHANGE')
print(f"无效交易所结果: {len(empty_result)} 家公司")

# 检查空结果
companies = get_random_sample(n=10)
if companies.empty:
    print("未找到公司")
else:
    print(f"找到 {len(companies)} 家公司")

# 所有函数都包含用于调试的日志记录
import logging
logging.basicConfig(level=logging.DEBUG)

# 现在函数调用将显示调试信息
companies = get_popular_companies()
```

## 性能考量

- **缓存**: `get_all_companies()` 使用 LRU 缓存以提高性能
- **惰性求值**: CompanySubset 操作效率高，不会不必要地复制数据
- **内存效率**: 函数在可能的情况下使用 DataFrame 视图
- **批处理操作**: 使用 combine/intersect 函数而不是循环以获得更好的性能

```python
# 高效：使用批处理操作
company_sets = [
    get_companies_by_exchanges('NYSE'),
    get_companies_by_exchanges('Nasdaq'),
    get_popular_companies()
]
combined = combine_company_sets(company_sets)

# 效率较低：循环中的多个单独操作
# combined = pd.DataFrame()
# for exchange in ['NYSE', 'Nasdaq']:
#     exchange_companies = get_companies_by_exchanges(exchange)
#     combined = pd.concat([combined, exchange_companies])  # 避免这种模式
```

## 与 Edgar 工具集成

公司子集与其他 Edgar 工具无缝集成：

```python
from edgar import Company
from edgar.reference.company_subsets import get_tech_giants

# 获取科技公司并分析其最新文件
tech_companies = get_tech_giants()

for _, company_info in tech_companies.head(5).iterrows():
    try:
        company = Company(company_info['ticker'])
        latest_filing = company.get_filings(form='10-K').latest()
        print(f"{company_info['ticker']}: 最新 10-K 备案日期 {latest_filing.filing_date}")
    except:
        print(f"{company_info['ticker']}: 未找到近期 10-K")
```

## 最佳实践

1. **使用适当的样本量**：不要抽取超出分析所需的公司数量
2. **设置随机种子**：使用 `random_state` 参数以获得可重现的结果
3. **处理空结果**：始终检查返回的 DataFrame 是否为空
4. **高效地组合操作**：使用 CompanySubset 的方法链以获得可读的代码
5. **缓存结果**：如果将多次重用公司子集，请存储它们
6. **验证数据**：检查您的过滤器是否返回预期结果

```python
# 良好：可重现且高效
companies = (CompanySubset()
            .from_exchange('NYSE')
            .sample(100, random_state=42)
            .get())

# 存储以备重用
cached_companies = companies.copy()

# 良好：检查空结果
if not companies.empty:
    print(f"分析已准备就绪，包含 {len(companies)} 家公司")
else:
    print("未找到符合条件的公司")
```
本模块提供了一个全面的工具包，用于创建根据您的特定研究、分析或教育需求量身定制的公司子集。简单函数与强大流畅接口的结合，使得创建简单选择和复杂、多标准的公司数据集都变得轻而易举。
