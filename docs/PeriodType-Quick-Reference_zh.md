# PeriodType 快速参考

**FEAT-003：EdgarTools 的 PeriodType 枚举**
通过 IDE 自动补全和财务报告期间的参数验证增强开发人员体验。

## 📋 可用期间类型

| 枚举值 | 字符串值 | 描述 | 用例 |
|------------|-------------|-------------|----------|
| `PeriodType.ANNUAL` | "annual" | 年度报告期间 | 完整财政年度财务数据 |
| `PeriodType.QUARTERLY` | "quarterly" | 季度报告期间 | 3 个月期间财务数据 |
| `PeriodType.MONTHLY` | "monthly" | 月度报告期间 | 月度财务数据（罕见） |
| `PeriodType.TTM` | "ttm" | 过去十二个月 | 滚动 12 个月业绩 |
| `PeriodType.YTD` | "ytd" | 年初至今 | 本年度业绩 |

### 便捷别名
| 别名 | 相同 | 注意 |
|-------|---------|--------|
| `PeriodType.YEARLY` | `PeriodType.ANNUAL` | 替代命名 |
| `PeriodType.QUARTER` | `PeriodType.QUARTERLY` | 较短形式 |

## 🚀 基本用法

### 导入
```python
from edgar.enums import PeriodType, PeriodInput, validate_period_type
```

### 函数参数（新样式）
```python
from edgar import Company
from edgar.enums import PeriodType

# 增强了财务报表的自动补全功能
company = Company("AAPL")

# 新增：get_facts() 中的直接期间类型过滤
annual_facts = company.get_facts(period_type=PeriodType.ANNUAL)
quarterly_facts = company.get_facts(period_type=PeriodType.QUARTERLY)

# 新增：将事实导出到 DataFrame 进行自定义分析
df = annual_facts.to_dataframe()
print(df.head())

# 过滤和分析
revenue_facts = df[df['concept'].str.contains('Revenue')]
print(revenue_facts[['fiscal_year', 'numeric_value']])

# 新增：带有 PeriodType 枚举的查询接口
facts = company.get_facts()
annual_facts = facts.query().by_period_type(PeriodType.ANNUAL).execute()
quarterly_facts = facts.query().by_period_type(PeriodType.QUARTERLY).execute()

# 现有方法仍然有效（向后兼容）
annual_income = facts.income_statement(annual=True)       # 年度期间
quarterly_income = facts.income_statement(annual=False)   # 季度期间
```

### 向后兼容性（现有样式）
```python
# 仍然有效 - 没有重大更改
from edgar import Company

company = Company("AAPL")
facts = company.get_facts()
annual_income = facts.income_statement(annual=True)
quarterly_income = facts.income_statement(annual=False)
```

## 🛡️ 增强验证

### 智能错误消息
```python
from edgar.enums import validate_period_type

# 拼写错误检测
try:
    validate_period_type("anual")  # 拼写错误
except ValueError as e:
    print(e)  # 错误：“无效的期间类型 'anual'。您是指：annual 吗？”

# 无效输入
try:
    validate_period_type("invalid")
except ValueError as e:
    print(e)  # 错误：“无效的期间类型 'invalid'。使用 PeriodType 枚举进行自动补全...”
```

## 🔧 函数集成

### 类型提示
```python
from edgar.enums import PeriodInput, PeriodType, validate_period_type

def analyze_financials(ticker: str, period: PeriodInput = PeriodType.ANNUAL) -> str:
    """带有 PeriodType 参数的函数。"""
    validated_period = validate_period_type(period)
    return f"分析 {ticker} {validated_period} 财务数据"

# 用法
result1 = analyze_financials("AAPL", PeriodType.QUARTERLY)  # IDE 自动补全
result2 = analyze_financials("MSFT", "ttm")                 # 字符串仍然有效
```

### 从布尔年度迁移
```python
from edgar.enums import PeriodInput, PeriodType, validate_period_type

# 旧模式
def old_style(annual: bool = True) -> str:
    period = "annual" if annual else "quarterly"
    return f"获取 {period} 数据"

# 新模式 - 更具表现力
def new_style(period: PeriodInput = PeriodType.ANNUAL) -> str:
    period_str = validate_period_type(period)
    return f"获取 {period_str} 数据"

# 优点：
# ✅ 支持 TTM、YTD、月度（不仅仅是年度/季度）
# ✅ IDE 自动补全 
# ✅ 验证可防止拼写错误
# ✅ 自文档代码
```

## 📚 便捷集合

```python
from edgar.enums import STANDARD_PERIODS, SPECIAL_PERIODS, ALL_PERIODS

# 最常见的期间
for period in STANDARD_PERIODS:
    print(f"标准：{period}")  # ANNUAL, QUARTERLY

# 特殊分析期间  
for period in SPECIAL_PERIODS:
    print(f"特殊：{period}")   # TTM, YTD

# 所有可用期间
for period in ALL_PERIODS:
    print(f"可用：{period}") # 所有 5 种期间类型
```

## 🌍 实际示例

### 财务分析
```python
from edgar.enums import PeriodInput, PeriodType

def compare_performance(ticker: str, periods: list[PeriodInput]) -> dict:
    """比较公司在不同期间的业绩。"""
    from edgar import Company

    company = Company(ticker)
    results = {}

    for period in periods:
        # 新增：get_facts() 中的直接期间过滤
        try:
            period_facts = company.get_facts(period_type=period)
            if period_facts:
                # 从过滤后的事实中获取损益表数据
                income_stmt = period_facts.income_statement(periods=1)
                results[str(period)] = income_stmt
        except NotImplementedError:
            # 处理 TTM/YTD（尚未实现）
            facts = company.get_facts()
            if str(period) == "ttm":
                # 获取最近 4 个季度以计算 TTM
                data = facts.income_statement(annual=False, periods=4)
                results["ttm"] = data

    return results

# 混合类型用法
analysis = compare_performance("AAPL", [
    PeriodType.ANNUAL,     # 枚举
    "quarterly",           # 字符串
    PeriodType.MONTHLY     # 枚举 - 现在支持！
])

# 新增：增强的查询组合
company = Company("AAPL")
facts = company.get_facts()

# 将期间过滤与概念过滤结合
annual_revenue = facts.query().by_period_type(PeriodType.ANNUAL).by_concept("Revenue").execute()
quarterly_revenue = facts.query().by_period_type("quarterly").by_concept("Revenue").execute()

# 直接过滤特定期间类型
annual_facts = facts.filter_by_period_type(PeriodType.ANNUAL)
quarterly_facts = facts.filter_by_period_type(PeriodType.QUARTERLY)
```

### 批量处理
```python
from edgar.enums import PeriodInput, PeriodType

def process_companies(tickers: list[str],
                     period: PeriodInput = PeriodType.QUARTERLY) -> dict:
    """处理指定期间的多家公司。"""
    from edgar import Company
    from edgar.enums import validate_period_type

    period_str = validate_period_type(period)
    results = {}

    for ticker in tickers:
        company = Company(ticker)
        facts = company.get_facts()
        statement = None  # 初始化 statement 变量

        if period_str == "annual":
            statement = facts.income_statement(annual=True, periods=1)
        elif period_str == "quarterly":
            statement = facts.income_statement(annual=False, periods=1)

        if statement is not None:
            results[ticker] = statement

    return results

# 用法
from edgar.enums import PeriodType

tech_stocks = ["AAPL", "MSFT", "GOOGL"]
result = process_companies(tech_stocks, PeriodType.QUARTERLY)
```

### 期间迭代
```python
def comprehensive_analysis(ticker: str) -> dict:
    """分析公司在所有标准期间的业绩。"""
    from edgar import Company
    from edgar.enums import STANDARD_PERIODS

    company = Company(ticker)
    facts = company.get_facts()
    results = {}

    for period in STANDARD_PERIODS:
        # 每个期间在使用时都提供 IDE 自动补全
        statement = None  # 初始化 statement 变量

        if period.value == "annual":
            statement = facts.income_statement(annual=True, periods=2)
        elif period.value == "quarterly":
            statement = facts.income_statement(annual=False, periods=4)

        if statement is not None:
            results[period.value] = statement

    return results
```

## 💡 IDE 优势

使用 PeriodType，您的 IDE 将提供：

### 自动补全
当您键入 `PeriodType.` 时，您的 IDE 会显示：
```
PeriodType.ANNUAL     # 'annual' - 完整财政年度
PeriodType.QUARTERLY  # 'quarterly' - 3 个月期间  
PeriodType.MONTHLY    # 'monthly' - 月度期间
PeriodType.TTM        # 'ttm' - 过去十二个月
PeriodType.YTD        # 'ytd' - 年初至今
```

### 文档
将鼠标悬停在枚举值上可查看描述：
- **ANNUAL**：年度报告期间（完整财政年度）
- **QUARTERLY**：季度报告期间（3 个月期间）
- **TTM**：过去十二个月，用于滚动业绩分析

### 类型安全
您的 IDE 将警告：
- 无效的期间类型
- 错误的参数类型
- 运行时之前的潜在拼写错误

## 🔄 迁移指南

### 从布尔年度参数

**之前：**
```python
# 仅限于年度/季度
from edgar import Company

company = Company("AAPL")
facts = company.get_facts()
annual_income = facts.income_statement(annual=True)    # 年度数据
quarterly_income = facts.income_statement(annual=False)   # 季度数据
```

**之后：**
```python
# 丰富的期间支持和增强的查询功能
from edgar import Company

company = Company("AAPL")
facts = company.get_facts()

# 带有布尔参数的财务报表方法
annual_income = facts.income_statement(annual=True)     # 年度
quarterly_income = facts.income_statement(annual=False) # 季度

# 带有查询接口的高级期间过滤
ttm_facts = facts.query().by_period_length(12).get()   # 过去十二个月
quarterly_facts = facts.query().by_period_length(3).get() # 季度期间

# 带有期间规范的单个事实检索
revenue_2023 = facts.get_fact("Revenue", period="2023-FY")
revenue_q4 = facts.get_fact("Revenue", period="2023-Q4")
```

### 从字符串参数

**之前：**
```python
# 容易出错，没有自动补全
def analyze_data(period: str) -> str:
    return f"分析 {period} 数据"

analyze_data("annual")     # 可能会拼写错误为 "anual"
analyze_data("quarterly")  # 可能会拼写错误为 "quartly"
```

**之后：**
```python
# 自动补全可防止拼写错误
from edgar.enums import PeriodType, PeriodInput, validate_period_type

def analyze_data(period: PeriodInput) -> str:
    validated_period = validate_period_type(period)
    return f"分析 {validated_period} 数据"

analyze_data(PeriodType.ANNUAL)     # IDE 自动补全
analyze_data(PeriodType.QUARTERLY)  # IDE 自动补全

# 字符串仍然有效，带有验证
analyze_data("annual")     # 已验证，如果拼写错误则会显示有用的错误
```

## ⚖️ 与 FormType 的一致性

PeriodType 遵循与 FormType 相同的设计模式：

| 功能 | FormType | PeriodType |
|---------|----------|------------|
| **枚举类型** | `StrEnum` | `StrEnum` |
| **验证** | `validate_form_type()` | `validate_period_type()` |
| **类型提示** | `FormInput` | `PeriodInput` |
| **集合** | `PERIODIC_FORMS` 等 | `STANDARD_PERIODS` 等 |
| **错误处理** | 智能建议 | 智能建议 |
| **向后兼容** | ✅ 联合类型 | ✅ 联合类型 |

## 🎯 最佳实践

### 1. 新代码使用枚举
```python
# 推荐：增强开发人员体验
from edgar.enums import PeriodInput, PeriodType

def analyze_trends(period: PeriodInput = PeriodType.ANNUAL) -> str:
    return f"分析 {period} 的趋势"
```

### 2. 保持字符串兼容性
```python
# 支持两者以实现灵活性
from edgar.enums import PeriodInput, validate_period_type

def flexible_function(period: PeriodInput) -> str:
    validated = validate_period_type(period)  # 处理两者
    return f"处理 {validated} 数据"
```

### 3. 利用集合
```python
# 使用预定义集合
from edgar.enums import STANDARD_PERIODS

def process_period(period_type):
    return f"处理 {period_type}"

for period in STANDARD_PERIODS:
    result = process_period(period)
    print(result)
```

### 4. 提供良好的默认值
```python
# 使用有意义的默认值
from edgar.enums import PeriodInput, PeriodType

def get_financials(period: PeriodInput = PeriodType.ANNUAL) -> str:
    """大多数财务分析默认为年度。"""
    return f"获取 {period} 财务数据"
```

## 🚦 错误处理

### 常见错误和解决方案

```python
from edgar.enums import validate_period_type, PeriodType

# 字符串中的拼写错误
try:
    validate_period_type("anual")
except ValueError as e:
    print(e)  # "您是指：annual 吗？"

# 错误类型
try:
    validate_period_type("123")  # 使用字符串而不是整数
except ValueError as e:
    print(e)  # "无效的期间类型 '123'..."

# 完全无效
try:
    validate_period_type("invalid")
except ValueError as e:
    print(e)  # "使用 PeriodType 枚举进行自动补全..."
```

---

## 🆕 API 增强

**期间类型过滤功能**增加了直接过滤功能：

### 新方法
```python
# get_facts() 中的直接过滤
annual_facts = company.get_facts(period_type=PeriodType.ANNUAL)

# 查询接口过滤
facts.query().by_period_type(PeriodType.QUARTERLY)

# EntityFacts 过滤
facts.filter_by_period_type(PeriodType.ANNUAL)
```

### 增强的工作流程
```python
from edgar import Company
from edgar.enums import PeriodType

# 之前：多步过程
company = Company("AAPL")
facts = company.get_facts()
annual_income = facts.income_statement(annual=True)

# 之后：直接、直观的过滤
annual_facts = company.get_facts(period_type=PeriodType.ANNUAL)
annual_income = annual_facts.income_statement()

# 高级：查询组合
revenue_annual = company.get_facts().query()\    .by_concept("Revenue")\    .by_period_type(PeriodType.ANNUAL)\    .execute()
```

## 📈 影响总结

**期间类型过滤实现了 EdgarTools 的原则：**

- ✅ **简单而强大**：直接过滤消除了多步过程
- ✅ **对初学者友好**：IDE 自动补全显示过滤选项
- ✅ **愉悦的用户体验**：直观的 API，按预期工作
- ✅ **准确的财务数据**：类型安全的期间规范

**主要改进：**
- 🎯 期间类型的 IDE 自动补全
- 🛡️ 带有智能错误消息的增强验证
- ⚡ get_facts() 中的直接期间过滤
- 🔍 查询接口期间过滤
- 🔧 与现有 API 无缝集成
- 🔄 从布尔参数到清晰的迁移路径
- ⚖️ 与 FormType 枚举一致的设计
