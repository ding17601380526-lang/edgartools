# 公司组测试框架

一个简单而优雅的方法，利用 `edgar.reference.company_subsets` API 作为基础，测试 EdgarTools 功能在精选公司组中的表现。

## 概述

传统的测试通常侧重于单个公司或小型的硬编码集。公司组测试框架能够对多样化的、精选的公司组进行系统测试，以确保功能在以下不同方面都能稳健运行：

- **公司规模**（巨头公司、中型公司、小型公司）
- **行业**（科技、金融、医疗保健、零售）
- **交易所**（纽约证券交易所、纳斯达克、场外交易市场）
- **数据质量水平**（全面备案与稀疏备案）

## 主要优点

✅ **代表性测试**：对具有统计学意义的公司样本进行测试
✅ **边缘案例发现**：识别与不同公司类型的兼容性问题
✅ **成功率指标**：通过量化的成功率衡量功能稳健性
✅ **可维护性**：利用现有的公司子集基础设施
✅ **灵活性**：易于创建自定义组以满足特定的测试需求

## 基本用法

### 快速示例

```python
from edgar.reference.company_subsets import get_tech_giants

def test_standardized_concepts_on_tech_giants():
    """在主要科技公司上测试新的标准化API。"""
    tech_companies = get_tech_giants().head(10)

    passed = 0
    for _, company_info in tech_companies.iterrows():
        try:
            company = Company(company_info['ticker'])
            facts = company.get_facts()

            # 测试功能
            revenue = facts.get_revenue()
            assert revenue is not None
            assert revenue > 1_000_000_000  # 科技巨头的收入应超过10亿美元

            passed += 1
            print(f"✅ {company_info['ticker']}: ${revenue/1e9:.1f}B")

        except Exception as e:
            print(f"❌ {company_info['ticker']}: {str(e)[:50]}")

    success_rate = (passed / len(tech_companies)) * 100
    print(f"成功率: {passed}/{len(tech_companies)} ({success_rate:.1f}%)")

    assert success_rate >= 80, "该功能应在80%以上的科技巨头公司上正常工作"
```

### 可用的公司组

该框架通过 `company_subsets` 提供预定义的公司组：

```python
from edgar.reference.company_subsets import (
    get_faang_companies,      # Meta, Apple, Amazon, Netflix, Google
    get_tech_giants,          # 主要科技公司
    get_dow_jones_sample,     # 道琼斯工业平均指数样本
    get_popular_companies,    # 按层级划分的热门股票
    CompanySubset             # 用于自定义组的流畅接口
)

# 预定义组
faang = get_faang_companies()                    # 5家公司
tech_giants = get_tech_giants()                  # 约13家公司
mega_cap = get_popular_companies(PopularityTier.MEGA_CAP)  # 前10名

# 使用流畅接口的自定义组
nasdaq_sample = (CompanySubset()
                .from_exchange("Nasdaq")
                .from_popular(PopularityTier.POPULAR)
                .sample(20, random_state=42)
                .get())
```

## 测试模式

### 模式 1：系统性功能验证

跨多个公司组测试新功能：

```python
def validate_standardized_concepts():
    """验证 FEAT-411 标准化概念在公司组之间的应用。"""

    groups_to_test = [
        ("FAANG", get_faang_companies()),
        ("Tech Giants", get_tech_giants().head(10)),
        ("Mega Cap", get_popular_companies(PopularityTier.MEGA_CAP)),
        ("NYSE Sample", CompanySubset().from_exchange("NYSE").sample(15).get())
    ]

    overall_results = []

    for group_name, companies in groups_to_test:
        print(f"
🧪 正在测试 {group_name} ({len(companies)} 家公司)")

        group_passed = 0
        for _, company_info in companies.iterrows():
            try:
                company = Company(company_info['ticker'])
                facts = company.get_facts()

                # 测试核心标准化方法
                revenue = facts.get_revenue()
                net_income = facts.get_net_income()
                assets = facts.get_total_assets()

                # 验证逻辑
                assert revenue is not None, "收入应可用"
                if net_income: assert isinstance(net_income, (int, float))
                if assets: assert assets > 0

                group_passed += 1
                print(f"  ✅ {company_info['ticker']}")

            except Exception as e:
                print(f"  ❌ {company_info['ticker']}: {str(e)[:60]}")

        success_rate = (group_passed / len(companies)) * 100
        overall_results.append((group_name, group_passed, len(companies), success_rate))
        print(f"  📊 {group_name}: {group_passed}/{len(companies)} ({success_rate:.1f}%)")

    # 总体评估
    total_passed = sum(r for r in overall_results)
    total_tested = sum(r for r in overall_results)
    overall_rate = (total_passed / total_tested) * 100

    print(f"
🏆 总体: {total_passed}/{total_tested} ({overall_rate:.1f}%)")
    return overall_rate >= 75  # 要求总体成功率达到 75%
```

### 模式 2：方法特定测试

跨公司多样性测试单个方法：

```python
def test_revenue_method_robustness():
    """测试 get_revenue() 方法在不同公司类型中的健壮性。"""

    # 创建多样化的测试集
    diverse_companies = (CompanySubset()
                        .from_exchange(["NYSE", "Nasdaq"])
                        .sample(50, random_state=42)
                        .get())

    results = {
        'has_revenue': 0,
        'positive_revenue': 0,
        'reasonable_values': 0,
        'concept_mapping_works': 0
    }

    for _, company_info in diverse_companies.iterrows():
        ticker = company_info['ticker']

        try:
            company = Company(ticker)
            facts = company.get_facts()

            # 测试收入方法
            revenue = facts.get_revenue()

            if revenue is not None:
                results['has_revenue'] += 1

                if revenue > 0:
                    results['positive_revenue'] += 1

                    # 测试合理的值范围（避免单位问题）
                    if 1_000_000 < revenue < 1_000_000_000_000:  # 100 万美元到 1 万亿美元
                        results['reasonable_values'] += 1

            # 测试概念映射功能
            revenue_concepts = ['Revenue', 'Revenues', 'NetSales']
            mapping_info = facts.get_concept_mapping_info(revenue_concepts)
            if isinstance(mapping_info, dict) and 'available' in mapping_info:
                results['concept_mapping_works'] += 1

        except Exception as e:
            print(f"Error with {ticker}: {str(e)[:50]}")

    total = len(diverse_companies)

    print("收入方法健壮性测试结果:")
    print(f"  📊 具有收入数据: {results['has_revenue']}/{total} ({results['has_revenue']/total*100:.1f}%)")
    print(f"  ✅ 正值: {results['positive_revenue']}/{total} ({results['positive_revenue']/total*100:.1f}%)")
    print(f"  🎯 合理范围: {results['reasonable_values']}/{total} ({results['reasonable_values']/total*100:.1f}%)")
    print(f"  🔍 映射信息有效: {results['concept_mapping_works']}/{total} ({results['concept_mapping_works']/total*100:.1f}%)")

    return results
```

### 模式 3：性能测试

衡量跨公司组的性能：

```python
import time

def performance_test_across_groups():
    """衡量标准化概念在公司组之间的性能。"""

    groups = [
        ("Small Set", get_faang_companies()),
        ("Medium Set", get_tech_giants()),
        ("Large Set", CompanySubset().from_popular().sample(30).get())
    ]

    for group_name, companies in groups:
        print(f"
⏱️ 性能测试: {group_name}")

        start_time = time.time()
        successful_calls = 0

        for _, company_info in companies.iterrows():
            try:
                company = Company(company_info['ticker'])
                facts = company.get_facts()

                # 计时标准化方法调用
                method_start = time.time()
                revenue = facts.get_revenue()
                net_income = facts.get_net_income()
                assets = facts.get_total_assets()
                method_time = time.time() - method_start

                if revenue is not None:
                    successful_calls += 1

                print(f"  {company_info['ticker']}: {method_time:.2f}s")

            except Exception as e:
                print(f"  {company_info['ticker']}: ERROR")

        total_time = time.time() - start_time
        avg_time = total_time / len(companies)

        print(f"  📈 总计: {total_time:.1f}s, 平均: {avg_time:.2f}s/公司")
        print(f"  ✅ 成功: {successful_calls}/{len(companies)}")
```

## 自定义公司组

为特定的测试场景创建自定义组：

### 特定行业组

```python
# 医疗保健公司
healthcare_companies = (CompanySubset()
                       .from_exchange(["NYSE", "Nasdaq"])
                       .filter_by(lambda df: df['name'].str.contains(
                           'health|medical|pharma|bio', case=False))
                       .sample(20, random_state=42)
                       .get())

# 金融服务
financial_companies = (CompanySubset()
                      .from_exchange("NYSE")
                      .filter_by(lambda df: df['name'].str.contains(
                          'bank|financial|insurance', case=False))
                      .top(15, by='ticker')
                      .get())
```

### 规模分层组

```python
# 多层样本
def create_size_stratified_group():
    mega_cap = get_popular_companies(PopularityTier.MEGA_CAP).head(5)
    mid_cap = (CompanySubset()
              .from_popular(PopularityTier.POPULAR)
              .exclude_tickers(mega_cap['ticker'].tolist())
              .sample(10, random_state=42)
              .get())
    small_cap = (CompanySubset()
                .from_exchange(["NYSE", "Nasdaq"])
                .exclude_tickers(mega_cap['ticker'].tolist() + mid_cap['ticker'].tolist())
                .sample(15, random_state=42)
                .get())

    from edgar.reference.company_subsets import combine_company_sets
    return combine_company_sets([mega_cap, mid_cap, small_cap])
```

### 地理/交易所组

```python
# 交易所比较
exchange_groups = {
    'NYSE': CompanySubset().from_exchange("NYSE").sample(25).get(),
    'NASDAQ': CompanySubset().from_exchange("Nasdaq").sample(25).get(),
    'Mixed': CompanySubset().from_exchange(["NYSE", "Nasdaq"]).sample(25).get()
}
```

## 与 CI/CD 集成

### Pytest 集成

```python
import pytest
from edgar.reference.company_subsets import get_tech_giants

@pytest.mark.parametrize("company_info", get_tech_giants().head(5).to_dict('records'))
def test_standardized_concepts_parametrized(company_info):
    """使用公司组的 Pytest 参数化测试。"""
    company = Company(company_info['ticker'])
    facts = company.get_facts()

    revenue = facts.get_revenue()
    assert revenue is not None, f"{company_info['ticker']} 应该有收入"
    assert revenue > 0, "收入应该为正"

def test_feature_success_rate():
    """测试功能在大多数公司上都能正常工作。"""
    tech_companies = get_tech_giants()

    passed = 0
    for _, company_info in tech_companies.iterrows():
        try:
            company = Company(company_info['ticker'])
            facts = company.get_facts()

            if facts.get_revenue() is not None:
                passed += 1
        except:
            continue

    success_rate = (passed / len(tech_companies)) * 100
    assert success_rate >= 70, f"成功率 {success_rate:.1f}% 低于 70% 阈值"
```

### 性能基准测试

```python
def benchmark_standardized_methods():
    """基准测试标准化方法以检测性能退化。"""
    import time

    companies = get_popular_companies(PopularityTier.POPULAR).head(20)

    times = []
    for _, company_info in companies.iterrows():
        try:
            start = time.time()

            company = Company(company_info['ticker'])
            facts = company.get_facts()

            # 测试所有标准化方法
            facts.get_revenue()
            facts.get_net_income()
            facts.get_total_assets()

            elapsed = time.time() - start
            times.append(elapsed)

        except:
            continue

    if times:
        avg_time = sum(times) / len(times)
        max_time = max(times)

        print(f"平均时间: {avg_time:.2f}s, 最长时间: {max_time:.2f}s")

        # 性能退化检查
        assert avg_time < 3.0, f"平均时间 {avg_time:.2f}s 太慢"
        assert max_time < 10.0, f"最长时间 {max_time:.2f}s 太慢"
```

## 最佳实践

### 1. 选择有代表性的群体

```python
# 良好实践：多样化、有代表性的样本
test_companies = (CompanySubset()
                 .from_exchange(["NYSE", "Nasdaq"])
                 .from_popular(PopularityTier.POPULAR)
                 .sample(30, random_state=42)  # 可重现
                 .get())

# 避免：过于狭窄或有偏见的样本
# tech_only = get_tech_giants()  # 对于通用功能测试来说过于狭窄
```

### 2. 设置适当的成功阈值

```python
# 根据功能成熟度和公司多样性调整阈值
thresholds = {
    'mega_cap': 95,      # 应该适用于几乎所有超大型公司
    'tech_giants': 90,   # 科技公司通常有良好的数据
    'popular': 80,       # 热门公司通常可靠
    'diverse_sample': 70,# 多样化样本包括边缘情况
    'random_sample': 60  # 随机样本包括低质量数据
}
```

### 3. 优雅地处理错误

```python
def robust_group_testing(companies, test_func, max_failures=5):
    """通过优雅的错误处理进行测试。"""
    results = {'passed': 0, 'failed': 0, 'errors': []}

    for _, company_info in companies.iterrows():
        try:
            test_func(company_info)
            results['passed'] += 1
        except Exception as e:
            results['failed'] += 1
            results['errors'].append(f"{company_info['ticker']}: {str(e)[:50]}")

            # 如果失败次数过多，则停止
            if results['failed'] >= max_failures:
                break

    return results
```

### 4. 记录群体特征

```python
def analyze_group_characteristics(companies):
    """分析公司群体的特征。"""
    print(f"群体分析 ({len(companies)} 家公司):")
    print(f"  交易所: {companies['exchange'].value_counts().to_dict()}")
    print(f"  名称长度: {companies['name'].str.len().describe()}")

    # 有助于理解某些测试通过/失败的原因
    return companies.describe()
```

## 实际案例

### 案例 1：FEAT-411 验证

标准化财务概念功能使用此框架进行验证：

```python
def validate_feat_411():
    """完成 FEAT-411 标准化概念的验证。"""

    test_groups = [
        ("FAANG", get_faang_companies(), 0),        # 应该 100% 通过
        ("科技巨头", get_tech_giants().head(10), 1),  # 允许 1 个失败
        ("特大市值", get_popular_companies(PopularityTier.MEGA_CAP), 1),
        ("多元化", CompanySubset().from_popular().sample(25).get(), 5)
    ]

    overall_success = True

    for group_name, companies, max_failures in test_groups:
        passed = test_standardized_concepts_on_group(companies, max_failures)
        success_rate = (passed / len(companies)) * 100

        min_rate = 100 if max_failures == 0 else 80
        if success_rate < min_rate:
            print(f"❌ {group_name} 失败: {success_rate:.1f}% < {min_rate}%")
            overall_success = False
        else:
            print(f"✅ {group_name} 通过: {success_rate:.1f}%")

    return overall_success
```

### 案例 2：跨交易所兼容性

```python
def test_cross_exchange_compatibility():
    """测试不同交易所之间的功能兼容性。"""

    exchanges = ['NYSE', 'Nasdaq', 'OTC']
    results = {}

    for exchange in exchanges:
        companies = (CompanySubset()
                    .from_exchange(exchange)
                    .sample(20, random_state=42)
                    .get())

        passed = 0
        for _, company_info in companies.iterrows():
            try:
                # 在此处测试您的功能
                company = Company(company_info['ticker'])
                facts = company.get_facts()

                if facts.get_revenue() is not None:
                    passed += 1
            except:
                continue

        success_rate = (passed / len(companies)) * 100
        results[exchange] = success_rate
        print(f"{exchange}: {passed}/{len(companies)} ({success_rate:.1f}%)")

    return results
```

## 结论

公司组测试框架将功能验证从临时测试转变为对代表性公司样本进行系统化、量化的验证。通过利用现有的公司子集基础设施，它提供了：

- 涵盖公司类型和特征的**全面覆盖**
- 用于功能稳健性评估的**量化成功指标**
- 使用现有、经过充分测试的基础设施的**可维护测试代码**
- 针对特定测试场景的**灵活定制**

这种方法确保了 EdgarTools 功能在 SEC 申报者的多样化环境中可靠运行，从市值巨大的科技公司到小型区域性企业。
