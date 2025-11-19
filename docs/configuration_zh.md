# 配置

EdgarTools 通过环境变量和程序化设置提供广泛的配置选项，以自定义行为、优化性能并确保符合 SEC 规定。

## 快速设置

对于大多数用户，您只需设置您的身份：

```bash
export EDGAR_IDENTITY="您的姓名 your.email@company.com"
```

或者在 Python 中：
```python
from edgar import set_identity
set_identity("您的姓名 your.email@company.com")
```

## 环境变量

### 必需配置

#### EDGAR_IDENTITY
**所有 SEC 请求必需**

设置 SEC EDGAR 请求的用户代理字符串。SEC 要求用于识别您的应用程序。

```bash
export EDGAR_IDENTITY="John Doe john.doe@company.com"
```

**格式选项：**
- "姓名 email@domain.com" - 全名和电子邮件（推荐）
- "email@domain.com" - 仅电子邮件（可接受）
- "公司名称 contact@company.com" - 公司标识

**Python 替代方案：**
```python
from edgar import set_identity
set_identity("John Doe john.doe@company.com")
```

### 性能和访问控制

#### EDGAR_ACCESS_MODE
控制 HTTP 请求行为和连接限制，以管理 SEC 服务器负载。

```bash
export EDGAR_ACCESS_MODE="NORMAL"
```

**可用模式：**

| 模式 | 超时 | 最大连接数 | 重试次数 | 用例 |
|------|---------|----------------|---------|----------|
| `NORMAL` | 15s | 10 | 3 | 默认 - 平衡性能 |
| `CAUTION` | 20s | 5 | 3 | 保守 - 减少服务器负载 |
| `CRAWL` | 25s | 2 | 2 | 最小影响 - 批量处理 |

**示例：**
```bash
# 高性能研究（默认）
export EDGAR_ACCESS_MODE="NORMAL"

# 生产环境的保守访问
export EDGAR_ACCESS_MODE="CAUTION"

# 批量数据处理，对服务器影响最小
export EDGAR_ACCESS_MODE="CRAWL"
```

### 本地数据存储

#### EDGAR_USE_LOCAL_DATA
启用 SEC 数据的本地缓存，以提高性能并减少 API 调用。

```bash
export EDGAR_USE_LOCAL_DATA="True"
```

**值：**
- "True"、"true"、"1" - 启用本地存储
- "False"、"false"、"0" - 禁用本地存储（默认）

**本地存储的优势：**
- 更快地重复访问相同数据
- 减少 SEC API 调用
- 离线访问缓存数据
- 批量操作性能更佳

**Python 替代方案：**
```python
from edgar import use_local_storage
use_local_storage(True)
```

#### EDGAR_LOCAL_DATA_DIR
设置本地数据存储的目录。

```bash
export EDGAR_LOCAL_DATA_DIR="/path/to/your/edgar/data"
```

**默认：** `~/.edgar`（用户主目录）

**目录结构：**
```
~/.edgar/                    # 根数据目录
├── requestcache/            # HTTP 响应缓存
├── filings/                 # 下载的备案数据
│   └── YYYYMMDD/            # 按日期组织
├── submissions/             # 公司提交数据
├── companyfacts/            # 公司事实数据
└── reference/               # 参考数据（股票代码等）
```

**示例设置：**
```bash
# 项目的自定义数据目录
export EDGAR_LOCAL_DATA_DIR="/project/edgar_data"
export EDGAR_USE_LOCAL_DATA="True"
```

### 安全和 SSL

#### EDGAR_VERIFY_SSL
控制 HTTPS 请求的 SSL 证书验证。

```bash
export EDGAR_VERIFY_SSL="true"
```

**值：**
- "true"（默认）- 验证 SSL 证书（推荐）
- "false"、"0"、"no"、"n"、"off" - 禁用 SSL 验证

**⚠️ 安全警告：** 仅在受控环境中禁用 SSL 验证。这会降低安全性，允许中间人攻击。

**禁用用例：**
- 具有自定义证书的企业代理环境
- 具有自签名证书的开发环境
- 具有 SSL 检查的网络环境

### HTTP 速率限制
速率限制在 `httpclient_ratelimiting` 中实现。

默认速率限制为每秒 9 个请求。SEC 的最大速率为每秒 10 个请求。要更改速率限制，请调用：`httpclient.update_rate_limiter(requests_per_second: int)`。

### 高级：分布式速率限制
分布式速率限制：速率限制使用 [pyrate_limiter](https://pypi.org/project/pyrate-limiter/) 实现。要使用分布式速率限制器，例如用于多进程，请定义 `httpclient._RATE_LIMITER`。有关详细信息，请参阅 pyrate_limiter 文档和示例。

### HTTP 缓存
Web 请求默认缓存，根据 `httpclient_cache` 中定义的规则。

#### 缓存目录

缓存目录在 `httpclient.CACHE_DIRECTORY` 中设置，默认设置为 `_cache`。将 `CACHE_DIRECTORY=None` 设置为禁用缓存。更改 `CACHE_DIRECTORY` 变量后调用 `httpclient.close_client()`。

#### 缓存规则
SEC 将所有请求标记为 NO-STORE 或 NO-CACHE，因此实现了自定义缓存控制器，其规则如下：
- `/submissions` URL 默认最多缓存 10 分钟，在 `MAX_SUBMISSIONS_AGE_SECONDS` 中设置
- `.*index/.*` URL 默认最多缓存 30 分钟，在 `MAX_INDEX_AGE_SECONDS` 中设置
- `/Archives/edgar/data` URL 永久缓存

有关实现，请参阅 `httpclient_cache`。

#### 高级：替代存储缓存
- 底层缓存是 FileStorage 缓存。虽然未实现，但可以通过覆盖 `get_transport` 和 `get_async_storage` 将其替换为 S3Storage 缓存。有关详细信息，请参阅 https://hishel.com/ 上的 S3Storage 和 AsyncS3Storage。

#### EDGAR_USE_RICH_LOGGING
启用带有富格式的增强控制台日志记录。

```bash
export EDGAR_USE_RICH_LOGGING="1"
```

**值：**
- "1" - 启用带有颜色和格式的富日志记录
- "0"（默认）- 标准日志记录

**优势：**
- 颜色编码的日志级别
- 增强可读性
- 进度条和状态指示器
- 更好的调试信息

## 程序化配置

### 设置身份

```python
from edgar import set_identity

# 程序化设置身份
set_identity("研究团队 research@university.edu")

# 验证身份是否已设置
from edgar.core import get_identity
print(f"当前身份：{get_identity()}")
```

### 本地存储控制

```python
from edgar import use_local_storage

# 启用本地存储
use_local_storage(True)

# 禁用本地存储
use_local_storage(False)

# 检查当前设置
from edgar.storage import using_local_storage
print(f"使用本地存储：{using_local_storage()}")
```

### HTTP 客户端配置

```python
from edgar.core import EdgarSettings

# 自定义访问模式
custom_settings = EdgarSettings(
    http_timeout=30,        # 30 秒超时
    max_connections=3,      # 最大 3 个并发连接
    retries=5              # 5 次重试
)

# 应用自定义设置（需要重启客户端）
```

## 配置配置文件

### 研究配置文件
针对交互式研究和分析进行优化：

```bash
export EDGAR_IDENTITY="研究员 researcher@university.edu"
export EDGAR_ACCESS_MODE="NORMAL"
export EDGAR_USE_LOCAL_DATA="True"
export EDGAR_USE_RICH_LOGGING="1"
```

### 生产配置文件
生产环境的保守设置：

```bash
export EDGAR_IDENTITY="生产系统 api@company.com"
export EDGAR_ACCESS_MODE="CAUTION"
export EDGAR_USE_LOCAL_DATA="True"
export EDGAR_LOCAL_DATA_DIR="/var/lib/edgar"
export EDGAR_VERIFY_SSL="true"
```

### 批量处理配置文件
对大规模数据处理的服务器影响最小：

```bash
export EDGAR_IDENTITY="批量处理器 batch@company.com"
export EDGAR_ACCESS_MODE="CRAWL"
export EDGAR_USE_LOCAL_DATA="True"
export EDGAR_LOCAL_DATA_DIR="/data/edgar"
```

### 开发配置文件
用于开发和测试的灵活设置：

```bash
export EDGAR_IDENTITY="开发人员 dev@company.com"
export EDGAR_ACCESS_MODE="NORMAL"
export EDGAR_USE_LOCAL_DATA="True"
export EDGAR_USE_RICH_LOGGING="1"
export EDGAR_VERIFY_SSL="false"  # 仅在需要代理时
```

## 配置文件设置

### .env 文件
在您的项目根目录中创建 `.env` 文件：

```bash
# .env 文件
EDGAR_IDENTITY=John Doe john.doe@company.com
EDGAR_ACCESS_MODE=NORMAL
EDGAR_USE_LOCAL_DATA=True
EDGAR_LOCAL_DATA_DIR=./edgar_data
EDGAR_USE_RICH_LOGGING=1
```

使用 python-dotenv 加载：
```python
from dotenv import load_dotenv
load_dotenv()

# 现在 EdgarTools 将使用环境变量
from edgar import Company
company = Company("AAPL")
```

### Shell 配置
添加到您的 shell 配置文件（`.bashrc`、`.zshrc` 等）：

```bash
# Edgar Tools 配置
export EDGAR_IDENTITY="您的姓名 your.email@company.com"
export EDGAR_ACCESS_MODE="NORMAL"
export EDGAR_USE_LOCAL_DATA="True"
export EDGAR_LOCAL_DATA_DIR="$HOME/.edgar"
```

## 数据管理

### 本地存储优势

当 `EDGAR_USE_LOCAL_DATA="True"` 时：

1.  **缓存**：HTTP 响应在本地缓存
2.  **离线访问**：以前访问过的数据可离线使用
3.  **性能**：更快地后续访问相同数据
4.  **减少 API 调用**：减少 SEC 服务器负载

### 存储空间注意事项

典型存储使用情况：
- **公司提交**：主要公司约 100MB
- **公司事实**：主要公司约 50MB
- **HTTP 缓存**：根据使用情况而异
- **单个备案**：每个 1-10MB

## 配置故障排除

### 检查当前配置

```python
import os
from edgar.core import get_identity

# 检查身份
print(f"身份：{get_identity()}")

# 检查访问模式
print(f"访问模式：{os.getenv('EDGAR_ACCESS_MODE', 'NORMAL')}")

# 检查本地数据设置
print(f"使用本地数据：{os.getenv('EDGAR_USE_LOCAL_DATA', 'False')}")
print(f"数据目录：{os.getenv('EDGAR_LOCAL_DATA_DIR', '~/.edgar')}")

# 检查 SSL 验证
print(f"验证 SSL：{os.getenv('EDGAR_VERIFY_SSL', 'true')}")
```

### 常见问题

#### 身份未设置
```python
# 错误：未设置身份
# 解决方案：
set_identity("您的姓名 your.email@company.com")
```

#### 权限错误
```bash
# 错误：写入 ~/.edgar 权限被拒绝
# 解决方案：检查目录权限或使用自定义目录
export EDGAR_LOCAL_DATA_DIR="/tmp/edgar"
```

#### SSL 验证错误
```bash
# 错误：SSL 证书验证失败
# 解决方案：禁用 SSL 验证（仅在安全时）
export EDGAR_VERIFY_SSL="false"
```

#### 连接超时
```bash
# 错误：慢速网络中连接超时
# 解决方案：使用更保守的设置
export EDGAR_ACCESS_MODE="CAUTION"
```

## 安全最佳实践

1.  **始终设置 EDGAR_IDENTITY** - SEC 合规性要求
2.  **保持 SSL 验证启用** - 仅在受控环境中禁用
3.  **保护数据目录** - 确保适当的文件权限
4.  **使用最小权限访问** - 不要以不必要的提升权限运行
5.  **监控数据使用情况** - 注意本地存储空间消耗

## Docker 配置

对于容器化部署：

```dockerfile
# Dockerfile
ENV EDGAR_IDENTITY="容器应用程序 app@company.com"
ENV EDGAR_ACCESS_MODE="CAUTION"
ENV EDGAR_USE_LOCAL_DATA="True"
ENV EDGAR_LOCAL_DATA_DIR="/app/edgar_data"

# 创建数据目录
RUN mkdir -p /app/edgar_data
VOLUME /app/edgar_data
```

## 配置验证

在运行分析之前验证您的配置：

```python
from edgar import Company
import os

def validate_config():
    """验证 EdgarTools 配置。"""
    issues = []
    
    # 检查身份
    try:
        from edgar.core import get_identity
        identity = get_identity()
        if not identity:
            issues.append("EDGAR_IDENTITY 未设置")
        elif "@" not in identity:
            issues.append("EDGAR_IDENTITY 应包含电子邮件")
    except:
        issues.append("无法检索 EDGAR_IDENTITY")
    
    # 检查数据目录
    if os.getenv('EDGAR_USE_LOCAL_DATA', 'False').lower() in ['true', '1']:
        data_dir = os.getenv('EDGAR_LOCAL_DATA_DIR', '~/.edgar')
        expanded_dir = os.path.expanduser(data_dir)
        if not os.path.exists(expanded_dir):
            try:
                os.makedirs(expanded_dir, exist_ok=True)
            except:
                issues.append(f"无法创建数据目录：{data_dir}")
    
    # 测试基本功能
    try:
        company = Company("AAPL")
        print(f"✓ 成功创建公司：{company.name}")
    except Exception as e:
        issues.append(f"基本功能测试失败：{e}")
    
    if issues:
        print("配置问题：")
        for issue in issues:
            print(f"  ❌ {issue}")
        return False
    else:
        print("✓ 配置验证成功")
        return True

# 运行验证
validate_config()
```

## 另请参阅

- **[安装指南](installation.md)** - EdgarTools 入门
- **[快速入门](quickstart.md)** - 您的首次分析
- **[性能最佳实践](resources/performance.md)** - 优化技巧
- **[故障排除](resources/troubleshooting.md)** - 常见问题和解决方案
