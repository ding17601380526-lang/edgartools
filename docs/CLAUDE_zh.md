# EdgarTools - 代理导航指南

**edgartools** 是一个用于导航 SEC Edgar 文件的 Python 库。

## 包结构

`edgar` 包按功能领域组织。使用本指南可以高效地导航代码库。

### 核心入口点

**顶层 API** (`__init__.py`)
- 主要通过 `Filing`、`Filings`、`Company` 等导入暴露给用户交互的函数和成员
- 用于常见任务（如 `find` 和 `obj`）的便捷函数

**已发布文件** (`_filings.py`)
- `Filing` - 核心文件数据模型，包含元数据和文档访问
- `Filings` - 文件的集合，具有过滤和操作功能
- `get_filings()` - 主要的文件检索函数

**当前文件访问** (`current_filings.py`)
- `CurrentFilings` - 访问所有公司的最新文件
- `get_current_filings()` - 检索最新文件

---

## 功能领域

### 1. 实体与公司数据 (`entity/`)
**目的**：来自 SEC API 的公司信息、提交和财务事实

**关键文件**：
- `core.py` - `Company`、`Entity`、`SecFiler` 类（主要领域模型）
- `entity_facts.py` - 用于 SEC 公司事实 API 的 `EntityFacts` 类
- `statement_builder.py` - 从事实构建财务报表
- `filings.py` - 用于公司特定文件访问的 `EntityFilings`
- `search.py` - 公司搜索功能
- `tickers.py` - 股票代码/CIK 查询工具

**常见模式**：
```python
company = Company("AAPL")           # 按股票代码获取公司
facts = company.get_facts()         # 财务事实 API
filings = company.get_filings()     # 公司文件
```

### 2. XBRL 处理 (`xbrl/`)
**目的**：解析 XBRL 数据并生成财务报表

**关键文件**：
- `xbrl.py` - `XBRL` 类，主要解析器和数据容器 (66KB)
- `facts.py` - 用于查询 XBRL 事实的 `FactsView`、`FactQuery` (55KB)
- `statements.py` - `Statement`、`StitchedStatement` 类 (46KB)
- `rendering.py` - 报表的富表格渲染 (72KB)
- `period_selector.py` - 报表的期间选择逻辑

**子包**：
- `parsers/` - 实例、模式、表示、计算链接库解析器
- `stitching/` - 多期间报表拼接 (`XBRLS` 类)
- `analysis/` - 财务指标、欺诈检测、比率

**常见模式**：
```python
xbrl = filing.xbrl()                # 从文件中获取 XBRL
statements = xbrl.statements        # 获取财务报表
facts = xbrl.facts                  # 查询事实
```

### 3. 文档解析 (`documents/`)
**目的**：HTML/XML 文档解析，并提取语义结构

**关键文件**：
- `document.py` - 具有节点树结构的 `Document` 类 (33KB)
- `parser.py` - 带有缓存的 `HTMLParser` (13KB)
- `search.py` - 带有 BM25 排名的 `DocumentSearch` (27KB)
- `nodes.py` - 节点类（标题、表格、文本等）
- `types.py` - `NodeType`、`SemanticType` 枚举

**子包**：
- `extractors/` - 部分检测（模式、目录、混合策略）
- `processors/` - 预处理/后处理
- `renderers/` - Markdown、文本、表格渲染
- `ranking/` - 部分排名和缓存

**常见模式**：
```python
doc = filing.document()             # 解析文件 HTML
searcher = DocumentSearch(doc)      # 创建搜索器
results = searcher.ranked_search("revenue", algorithm="bm25")
```

### 4. 专用表格

**投资公司** (`funds/`)
- `FundCompany`、`FundClass` - 基金领域模型
- `reports.py` - N-CSR、NPORT 报告表格

**内幕交易** (`ownership/`)
- `Ownership` - 表格 3/4/5 解析
- `ownershipforms.py` - 内幕交易数据

**其他表格**：
- `form144.py` - 表格 144（内幕销售）
- `thirteenf.py` - 13F（机构持股）
- `offerings/` - 表格 C、表格 D（私募）

### 5. 基础设施

**HTTP 和存储**：
- `httpclient.py` - SEC API HTTP 客户端
- `storage.py` - 本地文件缓存管理
- `core.py` - 配置、身份、日志记录

**实用工具**：
- `formatting.py` - 文本格式化
- `richtools.py` - 富终端显示
- `datatools.py` - 数据结构实用工具
- `xmltools.py` - XML 解析实用工具

**参考数据** (`reference/`)
- `tickers.py` - 股票代码参考数据
- `company_subsets.py` - 公司过滤（SIC 代码、交易所）
- `forms.py` - 表格类型参考

---

## 导航模式

### 按任务查找代码

**任务：获取公司文件**
→ 开始：`entity/core.py` (`Company` 类)
→ 然后：`entity/filings.py` (`EntityFilings`)
→ 或者：`_filings.py` (`get_filings()`)

**任务：解析财务报表**
→ 开始：`xbrl/xbrl.py` (`XBRL.from_filing()`)
→ 然后：`xbrl/statements.py` (`Statement` 类)
→ 构建：`entity/statement_builder.py`

**任务：从文档中提取文本**
→ 开始：`documents/parser.py` (`HTMLParser`)
→ 然后：`documents/document.py` (`Document` 类)
→ 搜索：`documents/search.py` (`DocumentSearch`)

**任务：处理特定表格类型**
→ 检查：`company_reports.py` 获取 10-K/10-Q/8-K
→ 或者：`ownership/`、`funds/`、`offerings/` 获取专用表格
→ 或者：`form144.py`、`thirteenf.py` 获取特定表格

**任务：访问参考数据**
→ 使用：`reference/` 包
→ 股票代码：`reference/tickers.py`
→ 公司：`reference/company_subsets.py`

---

## 数据流模式

### 文件 → 公司报告
```
Filing → filing.obj() → TenK/TenQ/EightK (专用报告类)
```

### 文件 → XBRL → 报表
```
Filing → filing.xbrl() → XBRL → xbrl.statements → Statement 对象
```

### 公司 → 财务数据
```
Company → company.get_facts() → EntityFacts → statement_builder → Statement
```

### 文件 → 文档 → 结构化数据
```
Filing → filing.document() → Document (节点树) → extractors → sections
```

---

## 测试

**位置**：`tests/` 目录（与 `edgar/` 同级）

### 目录结构

```
tests/
├── conftest.py                    # Pytest 配置、夹具和钩子
├── fixtures/                      # 示例文件和测试数据
│   └── xbrl2/                    # XBRL 测试夹具
├── issues/
│   ├── regression/               # 回归测试（自动标记）
│   └── reproductions/            # 问题重现测试
│       ├── data-quality/         # 数据质量问题
│       ├── entity-facts/         # 实体事实 API 问题
│       ├── filing-access/        # 文件访问问题
│       └── xbrl-parsing/         # XBRL 解析问题
├── batch/                        # 批量集成测试
├── perf/                         # 性能基准测试
├── research/                     # 实验性测试
├── manual/                       # 手动调查测试
└── test_*.py                     # 主要测试套件文件
```

---

## 测试基础设施

### Conftest.py (`tests/conftest.py`)

**目的**：带有夹具、钩子和 pytest 自定义功能的中央测试配置

**关键钩子**：

1. **`pytest_configure(config)`** - 禁用 HTTP 缓存以提高测试准确性
   - 使用 `--enable-cache` 标志覆盖
   - 为 pytest-xdist 并行测试配置分布式 SQLite 速率限制器

2. **`pytest_collection_modifyitems(items)`** - 自动标记回归测试
   - `regression/` 文件夹中的任何测试都会自动获得 `@pytest.mark.regression` 标记
   - 跨平台工作（处理 `/` 和 `\` 路径）
   - 回归测试**无需手动标记**！

**可用夹具**：

#### 会话范围的公司夹具（在整个测试运行期间缓存）
```python
@pytest.fixture(scope="session")
def aapl_company():
    """Apple Inc. - 用于一致的测试数据"""
    return Company("AAPL")

@pytest.fixture(scope="session")
def tsla_company():
    """Tesla Inc. - 用于一致的测试数据"""
    return Company("TSLA")
```

#### 模块范围的公司夹具（每个测试模块缓存）
```python
@pytest.fixture(scope="module")
def expe_company():    # Expedia Group
def nvda_company():    # NVIDIA Corporation
def snow_company():    # Snowflake Inc.
def msft_company():    # Microsoft Corporation
def amzn_company():    # Amazon.com Inc.
```

#### 文件夹具
```python
@pytest.fixture(scope="session")
def carbo_10k_filing():
    """CARBO CERAMICS INC 2018 年 10-K 文件"""

@pytest.fixture(scope="module")
def three_m_8k_filing():
    """3M CO 8-K 文件"""

@pytest.fixture(scope="module")
def ten_x_genomics_10k_filing():
    """10x Genomics 10-K 文件"""

@pytest.fixture(scope="module")
def apple_2024_10k_filing():
    """Apple Inc. 2024 年 10-K 文件"""
```

#### 缓存的文件集合
```python
@pytest.fixture(scope="session")
def filings_2022_q3():
    """2022 年第三季度文件 - 昂贵的网络调用已缓存"""

@pytest.fixture(scope="session")
def filings_2021_q1():
    """2021 年第一季度文件"""

@pytest.fixture(scope="session")
def filings_2021_q1_xbrl():
    """2021 年第一季度 XBRL 索引文件"""
```

**为什么要使用夹具？**
- **性能**：公司/文件对象在测试之间缓存
- **一致性**：整个测试套件使用相同的测试数据
- **DRY**：避免重复的设置代码
- **网络效率**：减少 SEC API 调用

---

## 测试标记

所有标记都在 `pyproject.toml` 的 `[tool.pytest.ini_options]` 下配置。

| 标记 | 目的 | 使用时机 | 示例 | 
|--------|---------|----------|---------|
| `@pytest.mark.fast` | 快速单元测试 (< 0.1s) | 无网络调用，纯逻辑 | `@pytest.mark.fast` | 
| `@pytest.mark.slow` | 慢速测试 (> 1s) | 大量处理，大数据 | `@pytest.mark.slow` | 
| `@pytest.mark.network` | 需要互联网 | 使用 `Company()`、`get_filings()`、`find()` | `@pytest.mark.network` | 
| `@pytest.mark.regression` | 回归测试 | 在 `regression/` 文件夹中**自动标记** | *(自动应用)* | 
| `@pytest.mark.batch` | 批量处理 | 跨多个文件/公司的测试 | `@pytest.mark.batch` | 
| `@pytest.mark.performance` | 性能测试 | 基准测试，性能分析 | `@pytest.mark.performance` | 
| `@pytest.mark.reproduction` | 问题重现 | 重现特定错误 | `@pytest.mark.reproduction` | 
| `@pytest.mark.integration` | 集成测试 | 多组件测试 | `@pytest.mark.integration` | 
| `@pytest.mark.data_quality` | 数据验证 | 验证数据正确性 | `@pytest.mark.data_quality` | 

**标记指南**：
- 无网络调用的测试 → `@pytest.mark.fast`
- 带有 `Company("AAPL")` 或 `get_filings()` 的测试 → `@pytest.mark.network`
- `tests/issues/regression/` 中的回归测试 → **无需标记**（自动应用）

---

## 测试命令

在 `pyproject.toml` 的 `[tool.hatch.envs.default.scripts]` 下配置。

### 基本测试命令
```bash
# 运行所有测试（排除手动和性能测试）
hatch run test-full

# 运行覆盖率测试
hatch run cov

# 不运行覆盖率测试
hatch run no-cov
```

### 基于类别的测试（顺序）
```bash
# 仅快速测试
hatch run test-fast

# 仅网络测试
hatch run test-network

# 仅慢速测试
hatch run test-slow

# 核心测试（排除慢速、网络、性能、批量测试）
hatch run test-core
```

### 并行测试命令（优化速度）
```bash
# 快速测试，完全并行化（安全 - 无网络调用）
hatch run test-fast-parallel

# 核心测试，有限并行化
hatch run test-core-parallel

# 安全并行执行的别名
hatch run test-parallel-safe
```

**重要提示**：只有快速测试应使用 `-n auto` 进行并行化，以避免 SEC 速率限制问题。网络和慢速测试必须顺序运行。

### CI 测试（排除回归测试以加快反馈）
```bash
# 快速 CI 测试
hatch run test-ci-fast

# 网络 CI 测试（不慢）
hatch run test-ci-network

# 慢速 CI 测试
hatch run test-ci-slow

# 核心 CI 测试
hatch run test-ci-core

# 所有 CI 测试（排除回归、手动、性能测试）
hatch run test-ci-all
```

### 回归测试（全面的错误预防）
```bash
# 仅运行回归测试
hatch run test-regression

# 运行所有测试，包括回归测试
hatch run test-full
```

### 其他测试类别
```bash
# 批量测试
hatch run test-batch

# 问题重现测试
hatch run test-reproduction

# 代码 Lint
hatch run lint

# 冒烟测试文件
hatch run smoke-filings
```

---

## 自动测试标记系统

EdgarTools 对回归测试使用**混合排除策略**：

1. **基于标记**：`-m 'not regression'` 排除标记的测试
2. **基于路径**：`--ignore=tests/issues/regression` 排除文件夹
3. **自动标记**：`conftest.py` 自动标记回归文件夹中的测试

**自动标记的工作原理**：
```python
# 在 conftest.py 中
def pytest_collection_modifyitems(items):
    for item in items:
        test_path = str(item.fspath)
        if "/regression/" in test_path or "\\regression\\" in test_path:
            item.add_marker(pytest.mark.regression)
```

**优点**：
- 防止忘记添加 `@pytest.mark.regression`
- 适用于人类和 AI 代理
- 确保 CI 排除可靠工作
- 基于目录结构，而非手动标记

---

## 编写测试 - 最佳实践

### 1. 选择合适的标记
```python
import pytest

@pytest.mark.fast
def test_datatools_listify():
    """纯逻辑，无网络 - 使用 @pytest.mark.fast"""
    assert listify("AAPL") == ["AAPL"]

@pytest.mark.network
def test_company_get_facts():
    """网络调用 - 使用 @pytest.mark.network"""
    company = Company("AAPL")
    facts = company.get_facts()
    assert facts is not None
```

### 2. 使用夹具进行常见设置
```python
@pytest.mark.network
def test_apple_filings(aapl_company):
    """使用会话范围的夹具以提高性能，而不是创建 Company"""
    filings = aapl_company.get_filings(form="10-K")
    assert len(filings) > 0
```

### 3. 回归测试位置
**放置在**：`tests/issues/regression/`
**命名**：`test_issue_<number>_<description>.py`
**标记**：**不需要**（自动应用）

```python
# 文件：tests/issues/regression/test_issue_429_statement_period_regression.py
# 无需标记 - 自动！

def test_issue_429_statement_period_selection():
    """测试比较期间是否正确选择"""
    # 针对问题 #429 的特定测试
    pass
```

### 4. 问题重现测试
**放置在**：`tests/issues/reproductions/<category>/`
**类别**：`data-quality/`、`entity-facts/`、`filing-access/`、`xbrl-parsing/`
**标记**：`@pytest.mark.reproduction`

```python
@pytest.mark.reproduction
@pytest.mark.network
def test_issue_332_6k_financials():
    """重现 6-K 文件无法访问财务数据的问题"""
    # 重现代码
    pass
```

### 5. 用于发现边缘情况的批量测试
```python
@pytest.mark.batch
@pytest.mark.slow
def test_xbrl_parsing_across_sp500():
    """测试跨 S&P 500 公司的 XBRL 解析"""
    companies = get_sp500_companies()
    for company in companies:
        # 测试每家公司
        pass
```

---

## 测试目录指南

| 目录 | 目的 | 标记 | CI 行为 |
|-----------|---------|--------|-------------|
| `tests/` | 主要测试套件 | 各种 | 包含 |
| `tests/issues/regression/` | 回归测试 | **自动：`regression`** | 排除（单独运行） |
| `tests/issues/reproductions/` | 问题重现 | `reproduction` | 包含 |
| `tests/batch/` | 批量测试 | `batch` | 排除 |
| `tests/perf/` | 性能测试 | `performance` | 排除（忽略路径） |
| `tests/manual/` | 手动调查 | `manual` | 排除（忽略路径） |
| `tests/research/` | 实验性测试 | 无 | 包含 |
| `tests/fixtures/` | 测试数据 | 不适用 | 非测试 |

---

## Pytest 配置

**关键设置**（来自 `pyproject.toml`）：

```toml
[tool.pytest.ini_options]
env = [
    "EDGAR_IDENTITY=Dev Gunning developer-gunning@gmail.com"
]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"
retries = 2              # 自动重试不稳定测试
retry_delay = 4          # 重试之间延迟 4 秒
```

**已安装插件**：
- `pytest-cov` - 覆盖率报告
- `pytest-env` - 环境变量注入
- `pytest-xdist` - 并行测试执行
- `pytest-asyncio` - 异步测试支持
- `pytest-retry` - 自动重试不稳定测试

---

## 常见测试模式

### 模式 1：测试公司数据访问
```python
@pytest.mark.network
def test_company_facts(aapl_company):
    """使用会话夹具以提高性能"""
    facts = aapl_company.get_facts()
    assert facts.revenue is not None
```

### 模式 2：测试文件访问
```python
@pytest.mark.network
def test_get_filings():
    filings = get_filings(2022, 3, form="10-K")
    assert len(filings) > 0
    assert all(f.form == "10-K" for f in filings)
```

### 模式 3：测试 XBRL 解析
```python
@pytest.mark.network
def test_xbrl_statements(aapl_company):
    filing = aapl_company.get_filings(form="10-K")[0]
    xbrl = filing.xbrl()
    assert xbrl.statements.income is not None
```

### 模式 4：测试文档解析（快速）
```python
@pytest.mark.fast
def test_document_node_creation():
    """无需网络 - 纯逻辑"""
    node = Heading(text="Revenue", level=2)
    assert node.text() == "Revenue"
    assert node.level == 2
```

### 模式 5：回归测试（自动标记）
```python
# 文件：tests/issues/regression/test_issue_429_regression.py
# 无需标记 - 自动！

def test_issue_429_statement_period_selection():
    """测试比较期间是否正确选择"""
    # 针对问题 #429 的特定测试
    pass
```


---

## 常见操作

### 搜索文件
```python
from edgar import find
filings = find(form="10-K", ticker="AAPL", amendments=False)
```

### 获取公司数据
```python
from edgar import Company
company = Company("AAPL")
facts = company.get_facts()
```

### 解析 XBRL
```python
filing = filings[0]
xbrl = filing.xbrl()
statements = xbrl.statements
income_stmt = statements.income
```

### 搜索文档
```python
from edgar.documents import DocumentSearch
doc = filing.document()
searcher = DocumentSearch(doc)
results = searcher.ranked_search("revenue growth", algorithm="bm25")
```

---

## 架构层

```
┌─────────────────────────────────────────┐
│  用户 API 层                            │
│  find(), Company(), get_filings()       │
└─────────────────────────────────────────┘
             ↓
┌─────────────────────────────────────────┐
│  领域模型                               │
│  Filing, Entity, XBRL, Statement, Doc   │
└─────────────────────────────────────────┘
             ↓
┌─────────────────────────────────────────┐
│  处理层                                 │
│  解析器、构建器、提取器                 │
└─────────────────────────────────────────┘
             ↓
┌─────────────────────────────────────────┐
│  数据访问层                             │
│  HTTP 客户端、存储、参考数据            │
└─────────────────────────────────────────┘
```

---

## 文件大小参考

可能需要上下文管理的大文件：
- `_filings.py` (72KB) - 核心文件 API
- `xbrl/xbrl.py` (66KB) - XBRL 解析器
- `xbrl/rendering.py` (72KB) - 报表渲染
- `entity/entity_facts.py` (63KB) - 事实 API
- `xbrl/facts.py` (55KB) - 事实查询
- `files/html.py` (65KB) - 传统 HTML 解析
- `company_reports.py` (37KB) - 报告类
- `documents/document.py` (33KB) - 文档模型
- `documents/search.py` (27KB) - 搜索接口

---

## 快速参考

| 需求 | 前往 |
|------|-------|
| 文件搜索/访问 | `_filings.py` | 
| 公司信息 | `entity/core.py` | 
| 财务报表 | `xbrl/statements.py` | 
| XBRL 解析 | `xbrl/xbrl.py` | 
| 文档解析 | `documents/parser.py` | 
| 文本搜索 | `documents/search.py` | 
| 10-K/10-Q 报告 | `company_reports.py` | 
| 内幕交易 | `ownership/` | 
| 投资基金 | `funds/` | 
| 参考数据 | `reference/` | 
| 配置 | `core.py` | 
| 存储/缓存 | `storage.py` | 

---

**版本**：检查 `edgar/__about__.py` 获取当前版本
**文档**：请参阅 `docs/` 目录获取详细指南

```