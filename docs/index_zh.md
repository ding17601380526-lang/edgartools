
# EdgarTools

**强大的 Python 库，用于 SEC 数据分析和财务研究**

EdgarTools 使访问、分析和从 SEC 申报中提取见解变得简单。无论您是分析公司财务、跟踪内幕交易还是研究投资基金，edgartools 都能为您提供所需的工具。

---

## 您可以做什么

**分析公司财务**

提取财务报表、计算比率并跟踪一段时间内的业绩。

```python
company = Company("AAPL")
financials = company.get_financials()
income_statement = financials.income_statement()
```

**跟踪内幕交易**

使用结构化数据对象监控表格 3、4 和 5 中的内幕交易。

```python
filings = company.get_filings(form="4").head(10)
transactions = pd.concat([f.obj()
                         .to_dataframe()
                         .fillna('')
                for f in filings])
```

**研究投资基金**

分析 13F 持股、跟踪投资组合变化并比较基金策略。

```python
fund = Company("BRK-A")
holdings = fund.get_filings(form="13F-HR").latest().obj()
```

**提取申报数据**

通过干净、结构化的数据提取访问自 1994 年以来的任何 SEC 申报。

```python
filing = company.get_filings(form="10-K").latest()
text = filing.text()  # 干净、可读的文本
```

## 主要功能

### 🚀 **易于使用**
- 简单、直观的 API，专为初学者和专家设计
- 包含真实世界示例的综合文档
- 自动处理边缘情况的智能默认值

### 📊 **完整的 SEC 数据访问**
- **所有申报类型**：10-K、10-Q、8-K、13F、表格 4、S-1 等
- **历史数据**：访问可追溯至 1994 年的申报
- **实时数据**：获取最新发布的申报

### 🔍 **高级 XBRL 支持**
- 从 XBRL 申报中提取结构化财务数据
- 使用标准化概念查询单个财务项目
- 自动处理复杂的财务报表层次结构

### ⚡ **性能优化**
- 高效处理大型数据集
- 本地缓存以最大限度地减少 API 调用
- 用于批量分析的批处理功能

### 🛠 **对开发人员友好**
- 类型提示和全面的错误处理
- Jupyter notebook 集成，具有丰富的显示效果
- 用于无缝数据分析的 Pandas DataFrame

## 安装

使用 pip 安装 edgartools：

```bash
pip install edgartools
```

或使用 uv 进行更快的安装：

```bash
uv pip install edgartools
```

## 2 分钟入门

1.  **安装并设置您的身份**（SEC 要求）：
```python
from edgar import *
set_identity("your.name@email.com")
```

2.  **查找一家公司并获取其最新的财务数据**：

```python
company = Company("TSLA")
latest_10k = company.get_filings(form="10-K").latest()
financials = latest_10k.obj().financials()
```
`

## 热门用例

### 财务分析
- 跨行业比较公司
- 跟踪一段时间内的财务业绩
- 计算和分析财务比率
- 构建自定义财务仪表板

### 投资研究
- 分析基金持股和策略变化
- 跟踪内幕买卖活动
- 通过 8-K 申报监控重大事件
- 研究 IPO 和新发行

### 学术研究
- 大规模财务数据分析
- 公司治理研究
- 市场效率研究
- 监管合规性分析

### AI/ML 应用
- 提取干净的文本用于自然语言处理
- 使用财务数据构建预测模型
- 自动化文档分析工作流程
- 为金融 AI 创建训练数据集
- **高级排名搜索**，具有 BM25 和语义结构感知

## 为什么选择 EdgarTools？

| 功能 | EdgarTools | 替代解决方案 |
|---|---|---|
| **易用性** | ✅ 简单、Pythonic 的 API | ❌ 需要复杂的设置 |
| **数据质量** | ✅ 干净、标准化的数据 | ⚠️ 原始数据需要处理 |
| **性能** | ✅ 针对大型数据集进行了优化 | ❌ 批量操作速度慢 |
| **文档** | ✅ 包含示例的综合文档 | ⚠️ 示例有限 |
| **积极开发** | ✅ 定期更新和功能 | ❌ 更新不频繁 |
| **社区** | ✅ 不断增长的用户群 | ⚠️ 社区有限 |

## 社区与支持

- **📖 文档**：综合指南和 API 参考
- **💬 GitHub 讨论**：提问和分享见解
- **🐛 问题跟踪器**：报告错误和请求功能
- **📧 电子邮件支持**：为企业用户提供直接支持

### 支持项目

如果您觉得 EdgarTools 有用，请考虑支持其开发：

<a href="https://www.buymeacoffee.com/edgartools" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="请我喝杯咖啡" style="height: 40px !important;width: 144px !important;" >
</a>

您的支持有助于为整个社区维护和改进 EdgarTools！

## 下一步是什么？

**[安装指南](installation.md)**

完整的设置说明和故障排除

**[快速入门教程](quick-guide.md)**

5 分钟内完成您的首次分析

**[API 参考](company.md)**

所有类和方法的完整文档

**[示例与食谱](examples.md)**

真实世界的分析模式和代码模板

**[高级搜索](advanced-search.md)**

BM25 排名、语义搜索和智能缓存

---

**准备好开始分析 SEC 数据了吗？** [安装 EdgarTools](installation.md) 并立即开始您的首次分析。