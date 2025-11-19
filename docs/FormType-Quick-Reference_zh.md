# FormType 快速参考指南

## 🚀 **入门**

```python
from edgar import Company
from edgar.enums import FormType

company = Company("AAPL")

# 新增：表单类型的 IDE 自动补全
filings = company.get_filings(form=FormType.ANNUAL_REPORT)

# 旧版：仍然完美运行
filings = company.get_filings(form="10-K")
```

## 📋 **所有可用的 FormType**

### **定期报告**
```python
FormType.ANNUAL_REPORT              # "10-K"
FormType.QUARTERLY_REPORT           # "10-Q" 
FormType.ANNUAL_REPORT_AMENDED      # "10-K/A"
FormType.QUARTERLY_REPORT_AMENDED   # "10-Q/A"
FormType.FOREIGN_ANNUAL             # "20-F"
FormType.CANADIAN_ANNUAL            # "40-F"
FormType.EMPLOYEE_BENEFIT_PLAN      # "11-K"
```

### **当前报告**  
```python
FormType.CURRENT_REPORT             # "8-K"
FormType.FOREIGN_CURRENT_REPORT     # "6-K"
```

### **委托书**
```python
FormType.PROXY_STATEMENT            # "DEF 14A"
FormType.PRELIMINARY_PROXY          # "PRE 14A"
FormType.ADDITIONAL_PROXY           # "DEFA14A"
FormType.MERGER_PROXY               # "DEFM14A"
```

### **注册声明**
```python
FormType.REGISTRATION_S1            # "S-1"
FormType.REGISTRATION_S3            # "S-3"
FormType.REGISTRATION_S4            # "S-4" 
FormType.REGISTRATION_S8            # "S-8"
FormType.FOREIGN_REGISTRATION_F1    # "F-1"
FormType.FOREIGN_REGISTRATION_F3    # "F-3"
FormType.FOREIGN_REGISTRATION_F4    # "F-4"
```

### **招股说明书**
```python
FormType.PROSPECTUS_424B1           # "424B1"
FormType.PROSPECTUS_424B2           # "424B2"
FormType.PROSPECTUS_424B3           # "424B3"
FormType.PROSPECTUS_424B4           # "424B4"
FormType.PROSPECTUS_424B5           # "424B5"
```

### **所有权报告**
```python
FormType.BENEFICIAL_OWNERSHIP_13D   # "SC 13D"
FormType.BENEFICIAL_OWNERSHIP_13G   # "SC 13G"
```

### **其他重要表格**
```python
FormType.SPECIALIZED_DISCLOSURE     # "SD"
FormType.ASSET_BACKED_SECURITIES    # "ARS"
FormType.LATE_10K_NOTICE           # "NT 10-K"
FormType.LATE_10Q_NOTICE           # "NT 10-Q"
```

## 📚 **表格集合**

```python
from edgar.enums import PERIODIC_FORMS, PROXY_FORMS, REGISTRATION_FORMS

# 预定义集合，用于常见工作流程
PERIODIC_FORMS      # [10-K, 10-Q, 10-K/A, 10-Q/A]
PROXY_FORMS         # [DEF 14A, PRE 14A, DEFA14A, DEFM14A]  
REGISTRATION_FORMS  # [S-1, S-3, S-4, S-8]
```

## ⚡ **使用示例**

### **基本用法**
```python
# 带有自动补全的年度报告
annual_filings = company.get_filings(form=FormType.ANNUAL_REPORT)

# 季度报告  
quarterly_filings = company.get_filings(form=FormType.QUARTERLY_REPORT)

# 当前报告 (8-Ks)
current_filings = company.get_filings(form=FormType.CURRENT_REPORT)
```

### **组合过滤器**
```python
# 最近的年度报告
filings = company.get_filings(
    form=FormType.ANNUAL_REPORT,
    year=[2022, 2023]
)

# 今年的委托书
proxies = company.get_filings(
    form=FormType.PROXY_STATEMENT,
    year=2023
)
```

### **多种表格类型**
```python
# 混合 FormType 和字符串
filings = company.get_filings(form=[
    FormType.ANNUAL_REPORT,
    FormType.QUARTERLY_REPORT,
    "8-K"  # 字符串仍然有效
])

# 使用表格集合
periodic_filings = company.get_filings(form=PERIODIC_FORMS)
```

## 🛡️ **错误处理**

```python
# 拼写错误会得到有用的建议
try:
    filings = company.get_filings(form="10k")  # 缺少连字符
except ValueError as e:
    print(e)
    # "无效的表单类型 '10k'。使用 FormType 枚举进行自动补全..."
```

## 🔄 **迁移指南**

### **无重大更改**
```python
# 所有现有代码均可正常运行：
company.get_filings(form="10-K")                    # ✅ 有效
company.get_filings(form=["10-K", "10-Q"])          # ✅ 有效  
company.get_filings(form="8-K", year=2023)          # ✅ 有效
```

### **逐步采用**
```python
# 选项 1：继续使用字符串
filings = company.get_filings(form="10-K")

# 选项 2：迁移到 FormType 进行自动补全
filings = company.get_filings(form=FormType.ANNUAL_REPORT)

# 选项 3：根据需要混合使用
filings = company.get_filings(form=[FormType.ANNUAL_REPORT, "8-K"])
```

## 💡 **IDE 优势**

- **自动补全**：输入 `FormType.` 查看所有 31 个选项
- **文档**：将鼠标悬停在枚举上可查看 SEC 表格代码  
- **类型安全**：mypy/PyCharm 捕获无效的表单参数
- **重构**：查找特定表单类型的所有用法

## 🔗 **链接**

- **GitHub 讨论**：[#423 类型提示实现](https://github.com/dgunning/edgartools/discussions/423)
- **功能分支**：`feat/strenum-type-hinting`
- **测试文件**：运行 `python formtype_demo_examples.py` 查看实时示例

---

*完美的向后兼容性 + 现代 Python 类型 = 快乐的开发人员！🎉*