# 快速入门指南

在 5 分钟内启动并运行 EdgarTools。本指南将带您从安装到进行首次有意义的分析。

## 先决条件

- Python 3.8 或更高版本
- 互联网连接
- Python 基础知识

## 第 1 步：安装 EdgarTools

```bash
pip install edgartools
```

## 第 2 步：设置您的身份

SEC 要求所有 API 用户表明自己的身份。设置一次您的身份：

```python
from edgar import set_identity

# 使用您的姓名和电子邮件（SEC 要求）
set_identity("John Doe john.doe@company.com")
```

**💡 提示：** 您还可以设置 `EDGAR_IDENTITY` 环境变量，以避免在每个脚本中都这样做。

## 第 3 步：您的首次申报

让我们看看 SEC Edgar 上可用的申报

```python
from edgar import *

filings = get_filings()
```

![申报](images/filings.png)


## 第 4 步：筛选内幕交易申报

要关注内幕交易活动，请筛选表格 4 申报：

```python
insider_filings = filings.filter(form="4")
```

![表格 4 申报](images/form4filings.png)

## 第 5 步：获取公司

如果您想专注于特定公司，可以使用 `Company` 类。例如，要分析苹果公司 (AAPL)：

```python
c = Company("AAPL")  # 苹果公司
```

![AAPL](images/AAPL.png)

## 第 6 步：获取公司的申报
您可以使用 `company.get_filings` 方法检索公司的所有申报：

```python
# 获取苹果公司最近的 SEC 申报
aapl_filings = c.get_filings()
```

![AAPL 申报](images/aapl-filings.png)

## 第 7 步：苹果公司的内幕申报

要分析苹果公司的内幕交易活动，请筛选表格 4 的申报：

```python
insider_filings = c.get_filings(form="4")
# 获取第一个内幕申报
f = insider_filings[0]

# 转换为 Form4 对象
form4 = f.obj()
```

![苹果内幕申报](images/aapl-form4.png)

## 您刚刚学到的

在 5 分钟内，您：

1.  ✅ **安装和配置** EdgarTools
2.  ✅ **检索和筛选** SEC 申报
3.  ✅ **专注于内幕交易** 与表格 4
4.  ✅ **分析特定公司** (苹果公司)
5.  ✅ **从申报中提取结构化数据**
6.  ✅ **将申报转换为数据对象** 以便轻松分析
7.  ✅ **探索公司申报** 和内幕活动

<!-- 
## 后续步骤

既然您已经了解了基础知识，请探索更高级的功能：

### 🔍 **深入分析**
- **[财务报表分析](guides/extract-statements.md)** - 资产负债表、现金流量表
- **[XBRL 查询](xbrl-querying.md)** - 自定义财务指标和比率
- **[时间序列分析](guides/compare-periods.md)** - 多年趋势分析

### 📈 **专门用例**
- **[内幕交易监控](guides/track-form4.md)** - 跟踪内幕交易
- **[基金持股分析](guides/analyze-13f.md)** - 研究机构投资
- **[事件监控](guides/monitor-8k.md)** - 通过 8-K 申报跟踪公司事件

### 🚀 **高级功能**
- **[批量处理](guides/bulk-processing.md)** - 分析数百家公司
- **[自定义仪表板](cookbook/dashboards.md)** - 构建交互式可视化
- **[AI 集成](guides/ai-integration.md)** - LLM 驱动的分析

### 📚 **学习资源**
- **[完整教程](tutorials/company-analysis.md)** - 分步指南
- **[API 参考](api/company.md)** - 完整文档
- **[食谱](cookbook/revenue-growth.md)** - 即用型食谱

### 速率限制
EdgarTools 自动处理 SEC 速率限制。如果您达到限制：
- 在请求之间添加延迟
- 使用本地缓存减少 API 调用
- 分小批量处理数据
-->

## 获取帮助

- **📖 [文档](https://edgartools.readthedocs.io/en/latest/)**：浏览我们全面的指南
- **💬 [GitHub 讨论](https://github.com/dgunning/edgartools/discussions)**：提问和分享见解
- **🐛 [问题](https://github.com/dgunning/edgartools/issues)**：报告错误或请求功能

## 支持 EdgarTools

如果您觉得本快速入门指南有帮助，请考虑支持 EdgarTools 的开发：

<a href="https://www.buymeacoffee.com/edgartools" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="请我喝杯咖啡" style="height: 40px !important;width: 144px !important;" >
</a>

您的支持有助于我们维护和改进 EdgarTools！

---

**🎉 恭喜！** 您现在可以使用 EdgarTools 分析 SEC 数据了。

**您的下一个分析目标是什么？** 选择上面的路径，深入探索财务数据分析的世界。