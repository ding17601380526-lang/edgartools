# StatementType 快速参考

**FEAT-005：EdgarTools 的报表类型分类**
通过 IDE 自动补全和财务报表类型的参数验证增强开发人员体验。

## 📋 可用报表类型

### 主要财务报表（四大报表）
| 枚举值 | 字符串值 | 描述 | 用例 |
|------------|-------------|-------------|----------|
| `StatementType.INCOME_STATEMENT` | `income_statement` | 损益表 | 收入、费用、净利润分析 |
| `StatementType.BALANCE_SHEET` | `balance_sheet` | 财务状况表 | 资产、负债、权益分析 |
| `StatementType.CASH_FLOW` | `cash_flow_statement` | 现金流量表 | 现金流入、流出、流动性分析 |
| `StatementType.CHANGES_IN_EQUITY` | `changes_in_equity` | 权益变动表 | 权益变动、股息、留存收益 |

### 综合报表
| 枚举值 | 字符串值 | 描述 | 用例 |
|------------|-------------|-------------|----------|
| `StatementType.COMPREHENSIVE_INCOME` | `comprehensive_income` | 综合收益表 | 包括其他综合收益在内的总综合收益 |

### 分析报表  
| 枚举值 | 字符串值 | 描述 | 用例 |
|------------|-------------|-------------|----------|
| `StatementType.SEGMENTS` | `segment_reporting` | 分部信息 | 业务分部业绩 |
| `StatementType.SUBSIDIARIES` | `subsidiaries` | 子公司信息 | 子公司详细信息 |
| `StatementType.FOOTNOTES` | `footnotes` | 财务报表附注 | 详细披露和附注 |
| `StatementType.ACCOUNTING_POLICIES` | `accounting_policies` | 重要会计政策 | 会计方法和原则 |

### 专业报表
| 枚举值 | 字符串值 | 描述 | 用例 |
|------------|-------------|-------------|----------|
| `StatementType.REGULATORY_CAPITAL` | `regulatory_capital` | 监管资本 | 银行资本充足率 |
| `StatementType.INSURANCE_RESERVES` | `insurance_reserves` | 保险准备金 | 保险损失准备金 |

### 便捷别名
| 别名 | 相同 | 注意 |
|-------|---------|--------|
| `StatementType.PROFIT_LOSS` | `StatementType.INCOME_STATEMENT` | 常见损益术语 |
| `StatementType.PL_STATEMENT` | `StatementType.INCOME_STATEMENT` | 损益简称 |
| `StatementType.FINANCIAL_POSITION` | `StatementType.BALANCE_SHEET` | IFRS 术语 |
| `StatementType.STATEMENT_OF_POSITION` | `StatementType.BALANCE_SHEET` | 替代命名 |
| `StatementType.CASH_FLOWS` | `StatementType.CASH_FLOW` | 复数形式 |
| `StatementType.EQUITY_CHANGES` | `StatementType.CHANGES_IN_EQUITY` | 较短形式 |

## 🚀 基本用法

### 导入
```python
from edgar.enums import StatementType, StatementInput, validate_statement_type
```

### 统一报表访问（新样式）
```python
from edgar import Company
from edgar.enums import StatementType

# 增强了自动补全功能
company = Company("AAPL")
income = company.get_statement(StatementType.INCOME_STATEMENT)      # IDE 自动补全！
balance = company.get_statement(StatementType.BALANCE_SHEET)
cash_flow = company.get_statement(StatementType.CASH_FLOW)
```

### 向后兼容性（现有样式）
```python
# 仍然有效 - 没有重大更改
income = company.get_statement("income_statement")
balance = company.get_statement("balance_sheet")

# 传统方法也仍然有效
income = company.get_income_statement()
balance = company.get_balance_sheet()
```

## 🛡️ 增强验证

### 智能错误消息
```python
from edgar.enums import validate_statement_type

# 拼写错误检测
try:
    validate_statement_type("income")  # 部分匹配
except ValidationError as e:
    # 错误：“无效的报表类型 'income'。您是指：income_statement 吗？”
    
try:
    validate_statement_type("balanc")  # 拼写错误
except ValidationError as e:
    # 错误：“无效的报表类型 'balanc'。您是指：balance_sheet 吗？”
    
# 上下文感知帮助
try:
    validate_statement_type("unknown")
except ValidationError as e:
    # 错误：“无效的报表类型 'unknown'。主要报表：
    # 'income_statement'（损益）、'balance_sheet'（财务状况）、...”
```

## 🔧 函数集成

### 类型提示
```python
from edgar.enums import StatementInput

def analyze_statement(company: str, statement: StatementInput) -> dict:
    """带有 StatementType 参数的函数。"""
    validated_statement = validate_statement_type(statement)
    return {"company": company, "statement": validated_statement, "analysis": "..."}

# 用法
result = analyze_statement("AAPL", StatementType.INCOME_STATEMENT)  # IDE 自动补全
result = analyze_statement("MSFT", "balance_sheet")                 # 字符串仍然有效
```

### 统一报表 API
```python
def get_statement(statement_type: StatementInput, periods: int = 4) -> Statement:
    """统一报表访问，具有增强验证功能。"""
    validated_type = validate_statement_type(statement_type)
    # 实现...
    return statement

# 优点：
# ✅ 单一方法，而不是 get_income_statement()、get_balance_sheet() 等
# ✅ 所有报表类型的 IDE 自动补全
# ✅ 一致的参数验证
# ✅ 可扩展到新的报表类型
```

## 📚 便捷集合

```python
from edgar.enums import (
    PRIMARY_STATEMENTS, 
    COMPREHENSIVE_STATEMENTS,
    ANALYTICAL_STATEMENTS, 
    SPECIALIZED_STATEMENTS,
    ALL_STATEMENTS
)

# 分析主要财务报表
for statement in PRIMARY_STATEMENTS:
    result = company.get_statement(statement)
    print(f"分析了 {statement.name}")

# 检查综合报表可用性
available_statements = []
for statement in COMPREHENSIVE_STATEMENTS:
    try:
        result = company.get_statement(statement)
        available_statements.append(statement)
    except StatementNotAvailable:
        pass

# 完整财务分析
all_results = {}
for statement in ALL_STATEMENTS:
    try:
        all_results[statement.value] = company.get_statement(statement)
    except Exception as e:
        all_results[statement.value] = f"不可用：{e}"
```

## 🌍 实际示例

### 财务分析工作流程
```python
def comprehensive_financial_analysis(ticker: str) -> dict:
    """分析公司所有主要报表。"""
    company = Company(ticker)
    results = {}
    
    for statement_type in PRIMARY_STATEMENTS:
        try:
            statement = company.get_statement(statement_type)
            results[statement_type.value] = analyze_statement_data(statement)
        except Exception as e:
            results[statement_type.value] = f"分析失败：{e}"
    
    return results

# 使用增强的错误处理
try:
    analysis = comprehensive_financial_analysis("AAPL")
    print(f"成功分析了 {len(analysis)} 种报表类型")
except ValidationError as e:
    print(f"无效输入：{e}")
```

### 报表分类
```python
def categorize_available_statements(company: Company) -> dict:
    """按类型分类可用报表。"""
    categories = {
        "primary": [],
        "analytical": [],
        "specialized": []
    }
    
    # 检查主要报表
    for statement in PRIMARY_STATEMENTS:
        if is_statement_available(company, statement):
            categories["primary"].append(statement.value)
    
    # 检查分析报表
    for statement in ANALYTICAL_STATEMENTS:
        if is_statement_available(company, statement):
            categories["analytical"].append(statement.value)
    
    return categories
```

### 教育用途
```python
def explain_statement_types() -> None:
    """解释财务报表的教育函数。"""
    explanations = {
        StatementType.INCOME_STATEMENT: "显示公司盈利能力 - 收入减去费用",
        StatementType.BALANCE_SHEET: "显示公司在某个时间点的资产和负债",
        StatementType.CASH_FLOW: "显示现金流动 - 经营、投资、融资",
        StatementType.CHANGES_IN_EQUITY: "显示权益变动 - 股息、留存收益"
    }
    
    print("财务报表类型：")
    for statement, explanation in explanations.items():
        print(f"  {statement.name}: {explanation}")
```

## 💡 IDE 优势

使用 StatementType，您的 IDE 将提供：

### 自动补全
当您键入 `StatementType.` 时，您的 IDE 会显示：
```
StatementType.INCOME_STATEMENT     # 'income_statement' - 损益表
StatementType.BALANCE_SHEET        # 'balance_sheet' - 财务状况  
StatementType.CASH_FLOW            # 'cash_flow_statement' - 现金流量
StatementType.CHANGES_IN_EQUITY    # 'changes_in_equity' - 权益变动
StatementType.COMPREHENSIVE_INCOME # 'comprehensive_income' - 总收益
...
```

### 文档
将鼠标悬停在枚举值上可查看描述：
- **INCOME_STATEMENT**：显示收入和费用的损益表
- **BALANCE_SHEET**：显示资产和负债的财务状况表
- **CASH_FLOW**：显示现金流动的现金流量表

### 类型安全
您的 IDE 将警告：
- 无效的报表类型
- 错误的参数类型  
- 运行时之前的潜在拼写错误

## 🔄 迁移指南

### 从多个方法到统一 API

**之前：**
```python
# 方法众多，难以发现
income = company.get_income_statement()
balance = company.get_balance_sheet()
cash_flow = company.get_cash_flow_statement()
# equity = company.get_changes_in_equity()  # 这个方法存在吗？
```

**之后：**
```python
# 带有自动补全的统一 API
income = company.get_statement(StatementType.INCOME_STATEMENT)
balance = company.get_statement(StatementType.BALANCE_SHEET)
cash_flow = company.get_statement(StatementType.CASH_FLOW)
equity = company.get_statement(StatementType.CHANGES_IN_EQUITY)  # 可发现！

# 字符串兼容性保持不变
income = company.get_statement("income_statement")  # 仍然有效
```

### 从字符串参数

**之前：**
```python
# 容易出错，没有自动补全
get_statement_data("income")        # 可能会拼写错误为 "inccome" 
get_statement_data("balance")       # 可能会拼写错误为 "balanc"
```

**之后：**
```python
# 自动补全可防止拼写错误
get_statement_data(StatementType.INCOME_STATEMENT)    # IDE 自动补全
get_statement_data(StatementType.BALANCE_SHEET)       # IDE 自动补全

# 字符串仍然有效，带有验证
get_statement_data("income_statement")    # 已验证，如果拼写错误则会显示有用的错误
```

## ⚖️ 与其他类型的一致性

StatementType 遵循与 FormType 和 PeriodType 相同的设计模式：

| 功能 | FormType | PeriodType | StatementType |
|---------|----------|------------|---------------|
| **枚举类型** | `StrEnum` | `StrEnum` | `StrEnum` |
| **验证** | `validate_form_type()` | `validate_period_type()` | `validate_statement_type()` |
| **类型提示** | `FormInput` | `PeriodInput` | `StatementInput` |
| **集合** | `PRIMARY_FORMS` 等 | `STANDARD_PERIODS` 等 | `PRIMARY_STATEMENTS` 等 |
| **错误处理** | 智能建议 | 智能建议 | 智能建议 |
| **向后兼容** | ✅ 联合类型 | ✅ 联合类型 | ✅ 联合类型 |

## 🎯 最佳实践

### 1. 新代码使用枚举
```python
# 推荐：增强开发人员体验
def analyze_financials(statement: StatementInput = StatementType.INCOME_STATEMENT):
    ...
```

### 2. 保持字符串兼容性  
```python
# 支持两者以实现灵活性
def flexible_statement_function(statement: StatementInput):
    validated = validate_statement_type(statement)  # 处理两者
    ...
```

### 3. 利用集合
```python
# 使用预定义集合
for statement in PRIMARY_STATEMENTS:
    process_statement(statement)
```

### 4. 提供教育背景
```python
# 帮助初学者理解财务报表
def get_statement_with_help(statement_type: StatementInput) -> Tuple[Statement, str]:
    """获取带有教育背景的报表。"""
    validated = validate_statement_type(statement_type)
    
    context = {
        "income_statement": "这显示了公司随时间的盈利能力",
        "balance_sheet": "这显示了公司在某个时间点拥有和欠下的东西"
    }.get(validated, "财务报表数据")
    
    return get_statement(statement_type), context
```

## 🚦 错误处理

### 常见错误和解决方案

```python
from edgar.enums import validate_statement_type, StatementType

# 字符串中的拼写错误
try:
    validate_statement_type("income")
except ValidationError as e:
    print(e)  # "您是指：income_statement 吗？"

# 错误类型
try:
    validate_statement_type(123)
except TypeError as e:
    print(e)  # "报表必须是 StatementType 或 str"

# 完全无效
try:
    validate_statement_type("invalid_statement")
except ValidationError as e:
    print(e)  # "使用 StatementType 枚举进行自动补全..."
```

---

## 📈 影响总结

**FEAT-005 实现了 EdgarTools 的原则：**

- ✅ **对初学者友好**：使财务报表探索变得可发现
- ✅ **简单而强大**：统一 API，涵盖全面的报表
- ✅ **愉悦的用户体验**：减少对可用报表类型的困惑

**主要改进：**
- 📊 财务报表类型的 IDE 自动补全
- 🛡️ 带有财务上下文的增强验证
- 🔧 统一报表访问 API
- 📚 报表类型的教育分类  
- 🔄 保持完全向后兼容
- ⚖️ 与 FormType 和 PeriodType 一致的设计

**讨论 423 类型提示路线图的第三阶段（扩展）完成！**
