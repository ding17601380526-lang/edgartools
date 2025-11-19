<p align="center">
<a href="https://github.com/dgunning/edgartools">
    <img src="docs/images/edgartools-logo.png" alt="EdgarTools Python SEC EDGAR library logo" height="80">
</a>
</p>

<h3 align="center">用于 SEC EDGAR 数据提取和分析的 Python 库</h3>

<p align="center">
  <a href="https://pypi.org/project/edgartools"><img src="https://img.shields.io/pypi/v/edgartools.svg" alt="PyPI - Version"></a>
  <a href="https://github.com/dgunning/edgartools/actions"><img src="https://img.shields.io/github/actions/workflow/status/dgunning/edgartools/python-hatch-workflow.yml" alt="GitHub Workflow Status"></a>
  <a href="https://www.codefactor.io/repository/github/dgunning/edgartools"><img src="https://www.codefactor.io/repository/github/dgunning/edgartools/badge" alt="CodeFactor"></a>
  <a href="https://github.com/pypa/hatch"><img src="https://img.shields.io/badge/%F0%9F%A5%9A-Hatch-4051b5.svg" alt="Hatch project"></a>
  <a href="https://github.com/dgunning/edgartools/blob/main/LICENSE"><img src="https://img.shields.io/github/license/dgunning/edgartools" alt="GitHub"></a>
  <a href="https://pypi.org/project/edgartools"><img src="https://img.shields.io/pypi/dm/edgartools" alt="PyPI - Downloads"></a>
</p>

<p align="center">
  <b>只需 3 行 Python 代码，即可从 SEC EDGAR 文件中提取财务数据，而不是 100 多行。通过为财务分析设计的直观 API，访问公司财务、内幕交易、基金持股和 XBRL 数据。</b>
</p>

![EdgarTools SEC filing data extraction demo](images/edgartools-demo.gif)

## 使用 Python 提取 SEC 文件数据

| 使用 EdgarTools                               | 不使用 EdgarTools                          |
|-----------------------------------------------|---------------------------------------------|
| ✅ 即时访问 1994 年以来的任何文件     | ❌ 花费数小时浏览 SEC.gov            |
| ✅ 简洁的 Python API，具有直观的方法     | ❌ 复杂的网络爬虫代码                 |
| ✅ 自动解析为 pandas DataFrame    | ❌ 手动提取财务数据       |
| ✅ 针对每种表格类型的专用数据对象 | ❌ 为每种文件类型编写自定义代码          |
| ✅ 一行代码转换为简洁、可读的文本 | ❌ 杂乱的 HTML 解析以提取文本    |
| ✅ 适用于 AI 管道的 LLM 就绪文本提取  | ❌ 额外的 AI/LLM 兼容性处理 |
| ✅ 自动限流以避免阻塞        | ❌ 速率限制的麻烦                   |

## 一行代码获取 Apple 的损益表

```python
balance_sheet = Company("AAPL").get_financials().balance_sheet()         
```

## 🚀 快速入门（2 分钟教程）

```python
# 1. 导入库
from edgar import *

# 2. 告诉 SEC 你是谁（SEC 规定要求）
set_identity("your.name@example.com")  # 替换为你的电子邮件

# 3. 查找公司
company = Company("MSFT")  # 微软

# 4. 获取公司文件
filings = company.get_filings() 

# 5. 按表格筛选
insider_filings = filings.filter(form="4")  # 内幕交易

# 6. 获取最新文件
insider_filing = insider_filings[0]

# 7. 转换为数据对象
ownership = insider_filing.obj()
```

![使用 Python 提取 Apple SEC 表格 4 内幕交易数据](images/aapl-insider.png)


## SEC 文件分析：实际解决方案

### 公司财务分析

**问题**：需要分析公司在多个时期的财务状况。

![使用 EdgarTools 分析 Microsoft SEC 10-K 财务数据](images/MSFT_financial_complex.png)

[查看完整代码](examples.md#company_financial_analysis)



## 📚 文档


- [用户旅程/示例](https://edgartools.readthedocs.io/en/latest/examples/)
- [快速指南](https://edgartools.readthedocs.io/en/latest/quick-guide/)
- [完整 API 文档](https://edgartools.readthedocs.io/)
- [EdgarTools 博客](https://www.edgartools.io)

## 👥 社区与支持

- [GitHub Issues](https://github.com/dgunning/edgartools/issues) - 错误报告和功能请求
- [讨论](https://github.com/dgunning/edgartools/discussions) - 问题和社区讨论

## 🔮 路线图

- **即将推出**：增强的财务数据可视化工具
- **开发中**：用于财务情绪分析的机器学习集成
- **计划中**：用于文件探索的交互式仪表板

## 🤝 贡献

我们欢迎社区贡献！你可以通过以下方式提供帮助：

- **代码**：修复错误、添加功能、改进文档
- **示例**：分享有趣的用例和示例
- **反馈**：报告问题或提出改进建议
- **传播**：给仓库加星，与同事分享

有关详细信息，请参阅我们的 [贡献指南](CONTRIBUTING.md)。

## ❤️ 赞助与支持

如果你觉得 EdgarTools 有价值，请考虑支持其开发：

<a href="https://www.buymeacoffee.com/edgartools" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" style="height: 40px !important;width: 144px !important;" >
</a>

你的支持有助于维护和改进 EdgarTools，造福整个社区！

## SEC 数据提取和分析的关键功能

- **全面的文件访问**：检索 1994 年以来的**任何** SEC 文件（10-K、10-Q、8-K、13F、S-1、表格 4 等）。
- **财务报表提取**：使用 XBRL 标签或常用名称轻松访问**资产负债表、损益表、现金流量表**和单个项目。
- **SEC EDGAR API**：对完整的 SEC 数据库进行编程访问。
- **智能数据对象**：将文件自动解析为结构化的 Python 对象。
- **基金持股分析**：提取和分析投资经理的 **13F 持股**数据。
- **内幕交易监控**：从**表格 3、4、5** 文件中获取结构化数据。
- **简洁文本提取**：一行代码将文件 HTML 转换为适用于 NLP 的简洁、可读文本。
- **目标部分提取**：提取特定部分，如**风险因素（项目 1A）**或 **MD&A（项目 7）**。
- **AI/LLM 就绪**：针对 AI 管道优化的文本格式和分块。
- **性能优化**：利用 `lxml` 和可能 `PyArrow` 等库实现高效数据处理。
- **XBRL 支持**：提取和分析 XBRL 标记数据。
- **直观的 API**：所有数据类型都具有简单、一致的接口。

EdgarTools 根据 [MIT 许可证](LICENSE) 分发。

## 📊 星星历史

[![Star History Chart](https://api.star-history.com/svg?repos=dgunning/edgartools&type=Timeline)](https://star-history.com/#dgunning/edgartools&Timeline)
