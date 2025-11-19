# 本地存储指南

**edgartools** 专为针对 **SEC Edgar** 的交互式查询而设计，这意味着它通常会向 SEC 网站发出 HTTP 请求以检索数据。例如，当您调用 `company.submissions` 或 `filing.attachments` 时，它会向 SEC 发出请求。

有时您希望最大限度地减少或消除这些请求：

1.  **性能**：通过避免网络请求来加快处理速度
2.  **离线使用**：在没有互联网访问或受限环境中工作
3.  **带宽效率**：减少数据使用并遵守 SEC 速率限制
4.  **开发**：使用缓存数据进行测试和开发

**edgartools** 提供了全面的本地存储功能来满足这些需求。

## 支持的本地数据类型

| 数据类型 | 描述 |
|---|---|
| **公司提交** | 公司元数据及其最近的 1000 份申报 |
| **公司事实** | 来自 XBRL 申报的标准化公司财务事实 |
| **申报附件** | 包含所有附件的完整申报文档 |
| **参考数据** | 公司和共同基金股票代码、交易所和其他查找 |

## 本地数据目录

### 默认位置
默认的本地数据目录是：
```
<USER_HOME>/.edgar
```

### 设置目录

您可以通过多种方式设置本地数据目录：

**方法 1：环境变量**
```bash
export EDGAR_LOCAL_DATA_DIR="/path/to/local/data"
```

**方法 2：编程方式（新）**
```python
from edgar import set_local_storage_path
import os

# 首先创建目录
os.makedirs("/tmp/edgar_data", exist_ok=True)

# 设置路径
set_local_storage_path("/tmp/edgar_data")
```

**方法 3：一步设置（新）**
```python
from edgar import use_local_storage
import os

# 一次性创建和设置目录，并启用本地存储
os.makedirs("/tmp/edgar_data", exist_ok=True)
use_local_storage("/tmp/edgar_data")
```

## 启用本地存储

### 基本用法

```python
from edgar import use_local_storage
import os

# 创建目录
os.makedirs("~/Documents/edgar", exist_ok=True)

# 一次性设置路径并启用
use_local_storage("~/Documents/edgar")
```

### 所有支持的模式

```python
# 1. 向后兼容
use_local_storage(True)    # 启用
use_local_storage(False)   # 禁用
use_local_storage()        # 启用（默认）

# 2. 新的直观语法
use_local_storage("/tmp/edgar_data")        # 路径为字符串
use_local_storage("~/Documents/edgar")      # Tilde 扩展
use_local_storage(Path.home() / "edgar")    # Path 对象

# 3. 高级控制
use_local_storage("/tmp/edgar", True)       # 设置路径并启用
use_local_storage("/tmp/edgar", False)      # 设置路径但保持禁用
```

### 检查状态

```python
from edgar import is_using_local_storage

if is_using_local_storage():
    print("本地存储已启用")
else:
    print("正在使用远程 SEC 数据")
```

## 将数据下载到本地存储

### 下载批量 SEC 数据

您可以使用 `download_edgar_data()` 函数下载批量 SEC 数据：

```python
from edgar import download_edgar_data

# 下载所有数据类型（提交、事实、参考数据）
download_edgar_data()

# 只下载特定的数据类型
download_edgar_data(
    submissions=True,   # 公司元数据和近期申报
    facts=True,        # 公司财务事实
    reference=True     # 股票代码、交易所等
)
```

### 下载完整的申报

使用 `download_filings()` 下载包含所有附件的单个申报：

```python
from edgar import download_filings

# 下载特定日期的所有申报
download_filings("2025-01-15")

# 下载某个日期范围内的申报
download_filings("2025-01-01:2025-01-15")

# 从某个开始日期开始下载
download_filings("2025-01-01:")

# 下载到某个结束日期为止
download_filings(":2025-01-15")
```

**注意：** 下载的申报存储在 `EDGAR_LOCAL_DATA_DIR/filings/YYYYMMDD/` 中。启用本地存储后，edgartools 会在发出 SEC 请求之前自动检查本地存储。

## 完整的工作流程示例

### 示例 1：快速开发设置

```python
from edgar import use_local_storage, download_edgar_data
import os

# 一条命令设置本地存储
os.makedirs("~/edgar_dev", exist_ok=True)
use_local_storage("~/edgar_dev")

# 下载必要的数据
download_edgar_data(submissions=True, reference=True)

# 现在所有查询在可用时都使用本地数据
from edgar import Company
apple = Company("AAPL")  # 使用本地数据
```

### 示例 2：高性能分析设置

```python
from edgar import use_local_storage, download_filings, get_filings
import os

# 设置高性能存储
os.makedirs("/tmp/edgar_fast", exist_ok=True)
use_local_storage("/tmp/edgar_fast")

# 下载特定的申报进行分析
filings = get_filings(form="10-K", year=2024)
download_filings(filings=filings)

# 所有后续操作都非常快
for filing in filings:
    financial_data = filing.xbrl()  # 从本地存储即时获取
```

### 示例 3：离线研究环境

```python
from edgar import use_local_storage, download_edgar_data, download_filings
import os

# 设置支持离线的环境
os.makedirs("~/research/edgar_offline", exist_ok=True)
use_local_storage("~/research/edgar_offline")

# 下载全面的数据集
download_edgar_data()  # 所有批量数据
download_filings("2024-01-01:2024-12-31")  # 全年的申报

# 现在可以完全离线工作
from edgar import Company, get_filings
companies = get_filings(form="10-K", year=2024)  # 从本地存储获取
```

## 筛选下载

### 下载特定的申报

您可以筛选只下载您需要的内容，而不是下载所有申报：

```python
from edgar import get_filings, download_filings

# 使用筛选器获取申报
filings = get_filings(form="10-K", year=2024).filter(exchange="NYSE")

# 只下载这些筛选后的申报
download_filings(filings=filings)
```

### 高级筛选示例

```python
# 只下载科技公司的 10-K 申报
tech_filings = (get_filings(form="10-K", year=2024)
                .filter(exchange=["NASDAQ", "NYSE"])
                
download_filings(filings=tech_filings)

# 下载近期的 8-K 申报进行特定分析
recent_8k = get_filings(form="8-K", filing_date="2025-01-01:")
download_filings(filings=recent_8k)
```

## 性能注意事项

### 存储空间

不同的数据类型需要不同的存储空间：

| 数据类型 | 通常大小 | 描述 |
|---|---|---|
| 参考数据 | ~50 MB | 股票代码、交易所、映射 |
| 公司事实 | ~2 GB | 压缩的财务事实 |
| 提交 | ~5 GB | 公司元数据和申报 |
| 每日申报 | ~100-500 MB | 一天的所有申报 |

### 下载时间

- **参考数据**：1-2 秒
- **公司事实**：2-3 分钟
- **公司提交**：2-3 分钟
- **每日申报**：3-15 分钟，具体取决于数量和时间

### 压缩

申报会自动压缩以节省空间。默认压缩级别设置为 6，但您可以将其调整为 9 以获得最大压缩：

```python
# 在下载期间启用压缩
download_filings("2025-01-15", compression_level=9)
```

## 目录结构

使用本地存储时，数据组织如下：

```
EDGAR_LOCAL_DATA_DIR/
├── reference/              # 股票代码和交易所数据
│   ├── company_tickers.json
│   ├── ticker.txt
│   └── ...
├── companyfacts/           # 公司财务事实
│   └── CIK[0-9]*.json
├── submissions/            # 公司提交数据
│   └── CIK[0-9]*.json
└── filings/               # 单个申报文档
    ├── 20250115/          # 按日期划分的申报
    │   ├── filing1.nc     # SGML 申报文档
    │   └── filing2.nc.gz  # 压缩的申报
    └── ...
```

## 最佳实践

### 1. 从小处着手

```python
# 只从参考数据开始
use_local_storage("~/edgar_test")
download_edgar_data(submissions=False, facts=False, reference=True)
```

### 2. 使用适当的存储

```python
# 用于高性能分析的快速 SSD
use_local_storage("/fast_ssd/edgar_data")

# 用于共享团队访问的网络存储
use_local_storage("/shared/team/edgar_data")
```

### 3. 监控存储使用情况

```python
from edgar.core import get_edgar_data_directory
import shutil

storage_path = get_edgar_data_directory()
total, used, free = shutil.disk_usage(storage_path)
print(f"存储使用情况：已使用 {used // (1024**3)} GB，可用 {free // (1024**3)} GB")
```

### 4. 增量更新

```python
# 定期只下载近期的申报
from datetime import datetime, timedelta

recent_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
download_filings(f"{recent_date}:")
```

## 故障排除

### 常见问题

**路径不存在：**
```python
# ❌ 这会失败
use_local_storage("/nonexistent/path")

# ✅ 首先创建目录
import os
os.makedirs("/tmp/edgar", exist_ok=True)
use_local_storage("/tmp/edgar")
```

**空间不足：**
```python
# 在大文件下载前检查可用空间
import shutil
_, _, free = shutil.disk_usage("/tmp")
if free < 10 * (1024**3):  # 10 GB
    print("警告：可用空间不足 10 GB")
```

**混合本地/远程数据：**
```python
# 确保数据源一致
from edgar import is_using_local_storage

if is_using_local_storage():
    print("正在使用本地存储")
else:
    print("正在使用远程 SEC 数据")
    # 如果需要，启用：use_local_storage(True)
```

## 迁移和备份

### 移动本地存储

```python
# 旧位置
old_path = "~/old_edgar"

# 新位置
new_path = "/new/location/edgar"
os.makedirs(new_path, exist_ok=True)

# 移动数据（在 Python 之外）
# cp -r ~/old_edgar/* /new/location/edgar/

# 更新 edgartools
use_local_storage(new_path)
```

### 备份策略

```python
# 创建关键数据的备份
import shutil
from datetime import datetime

backup_name = f"edgar_backup_{datetime.now().strftime('%Y%m%d')}"
shutil.copytree(get_edgar_data_directory(), f"/backups/{backup_name}")
```

## 摘要

edgartools 中增强的本地存储系统提供：

### 关键功能
- **`use_local_storage()`**：启用/禁用本地存储，并可选择设置路径
- **`set_local_storage_path()`**：设置存储目录路径
- **`is_using_local_storage()`**：检查当前状态
- **`download_edgar_data()`**：下载批量 SEC 数据
- **`download_filings()`**：下载单个申报

### 好处
- **显著的性能提升**：比远程请求快 10-100 倍
- **离线功能**：无需互联网连接即可工作
- **带宽效率**：减少网络使用并遵守 SEC 限制
- **灵活的配置**：多种配置和使用方式
- **全面的数据**：支持所有主要的 SEC 数据类型

### 快速入门
```python
import os
from edgar import use_local_storage, download_edgar_data

# 一行设置
os.makedirs("~/edgar", exist_ok=True)
use_local_storage("~/edgar")

# 下载必要的数据
download_edgar_data()

# 所有后续操作在可用时都使用本地存储
```

这个全面的本地存储系统使 edgartools 在开发和生产用例中都显著提高了效率。
