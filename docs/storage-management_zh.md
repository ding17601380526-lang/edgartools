# 存储管理指南

EdgarTools 提供全面的工具来管理、分析和优化您的本地 SEC 申报存储。

## 概述

存储管理模块提供：

- **📊 存储分析**：查看大小、文件计数、压缩率
- **🔍 申报可用性**：检查哪些申报可离线使用
- **💡 智能分析**：获取优化建议
- **🛠️ 优化工具**：压缩文件、清除缓存、删除旧数据

所有功能都可从主 `edgar` 包中获得：

```python
from edgar import (
    storage_info,           # 查看存储统计信息
    check_filing,           # 检查单个申报的可用性
    check_filings_batch,    # 检查多个申报
    availability_summary,   # 获取可用性摘要
    analyze_storage,        # 分析并提供建议
    optimize_storage,       # 压缩未压缩的文件
    cleanup_storage,        # 删除旧申报
    clear_cache,           # 清除 HTTP 缓存
)
```

## 存储分析

### 查看存储信息

获取本地 EdgarTools 存储的概述：

```python
from edgar import storage_info

# 获取存储统计信息
info = storage_info()
print(info)  # 漂亮的 Rich 面板显示
```

输出：
```
┌─────────────────────────────────────────────────────────────┐
│                   EdgarTools 本地存储                   │
├─────────────────────────────────────────────────────────────┤
│ 📊 总大小：        179.23 GB（未压缩）              │
│ 💾 磁盘使用情况：        53.77 GB（已压缩）                 │
│ 🗜️ 节省空间：       125.46 GB (70.0%)                     │
│ 📁 文件总数：       22,847                                │
│ 📄 申报：           18,234                                │
│ 📍 位置：          /Users/you/.edgar                     │
│                                                             │
│   filings:            18,234 个文件                          │
│   companyfacts:       3,456 个文件                           │
│   submissions:        892 个文件                             │
│   _cache:             265 个文件                             │
└─────────────────────────────────────────────────────────────┘
```

### 以编程方式访问存储数据

```python
from edgar import storage_info

info = storage_info()

# 检查大小
if info.total_size_compressed > 50e9:  # 超过 50 GB
    print(f"存储空间很大：{info.total_size_compressed / 1e9:.1f} GB")

# 检查压缩率
print(f"压缩节省：{info.compression_ratio:.1%}")

# 按类型检查文件计数
print(f"申报：{info.by_type.get('filings', 0):,}")
print(f"公司事实：{info.by_type.get('companyfacts', 0):,}")
```

### 强制刷新

为了提高性能，存储信息会缓存 60 秒。要强制进行全新扫描：

```python
info = storage_info(force_refresh=True)
```

## 申报可用性

### 检查单个申报

检查本地存储中是否有特定的申报：

```python
from edgar import Company, check_filing

# 获取申报
company = Company("AAPL")
filing = company.latest("10-K")

# 检查可用性
if check_filing(filing):
    print("✓ 可离线使用")
else:
    print("✗ 需要下载")
```

### 检查多个申报

高效地检查许多申报的可用性：

```python
from edgar import get_filings, check_filings_batch

# 获取一些申报
filings = get_filings(form="10-K", filing_date="2024-01-01").sample(100)

# 检查可用性
availability = check_filings_batch(filings)

# 筛选可用的申报
available_filings = [f for f in filings if availability[f.accession_no]]
print(f"找到 {len(available_filings)} 个可离线使用的申报")
```

### 获取可用性摘要

获取快速摘要字符串：

```python
from edgar import get_filings, availability_summary

filings = get_filings(filing_date="2024-01-15").head(100)
print(availability_summary(filings))
# 输出：“100 个申报中有 45 个可离线使用 (45%)”
```

## 存储分析

### 分析存储并提供建议

获取智能分析和优化建议：

```python
from edgar import analyze_storage

analysis = analyze_storage()
print(analysis)
```

输出：
```
┌─────────────────────────────────────────────────────────────┐
│                      存储分析                        │
├─────────────────────────────────────────────────────────────┤
│ 📊 当前大小：      53.77 GB                              │
│ 💾 文件总数：       22,847                                │
│ 💰 可能节省的空间： 12.34 GB                              │
│                                                             │
│ ⚠️  发现问题：                                           │
│   • 发现 1,234 个未压缩文件 (17.63 GB)              │
│   • 缓存目录包含 265 个文件 (2.15 GB)          │
│                                                             │
│ 💡 建议：                                         │
│   • 运行 optimize_storage() 压缩文件（约 12.3 GB）    │
│   • 运行 clear_cache() 释放 2.2 GB                    │
│   • 考虑 cleanup_storage(days=365) 删除           │
│     456 个旧申报 (8.9 GB)                               │
└─────────────────────────────────────────────────────────────┘
```

### 以编程方式使用分析

```python
from edgar import analyze_storage

analysis = analyze_storage()

# 检查问题
if analysis.issues:
    print("发现问题：")
    for issue in analysis.issues:
        print(f"  - {issue}")

# 检查可能节省的空间
if analysis.potential_savings_bytes > 1e9:  # 超过 1 GB
    print(f"可以节省 {analysis.potential_savings_bytes / 1e9:.1f} GB")

# 遵循建议
for rec in analysis.recommendations:
    print(f"✓ {rec}")
```

## 存储优化

### 压缩文件

压缩未压缩的文件以节省磁盘空间：

```python
from edgar import optimize_storage

# 首先，看看会发生什么（试运行）
result = optimize_storage(dry_run=True)
print(f"将压缩 {result['files_compressed']} 个文件")
print(f"将节省 {result['bytes_saved'] / 1e9:.1f} GB")

# 然后真正执行
result = optimize_storage(dry_run=False)
print(f"已压缩 {result['files_compressed']} 个文件")
print(f"已节省 {result['bytes_saved'] / 1e9:.1f} GB")
```

**注意**：库会透明地处理压缩文件，因此读取 `.json.gz` 文件与读取 `.json` 文件完全相同。

### 清除缓存

清除 HTTP 缓存目录以释放空间：

```python
from edgar import clear_cache

# 预览将清除的内容
result = clear_cache(dry_run=True)
print(f"将释放 {result['bytes_freed'] / 1e9:.1f} GB")

# 清除缓存
result = clear_cache(dry_run=False)
print(f"已清除 {result['files_deleted']} 个缓存文件")
print(f"已释放 {result['bytes_freed'] / 1e9:.1f} GB")
```

**注意**：缓存会按需自动重建，因此可以随时安全运行。

### 删除旧申报

删除超过指定天数的申报：

```python
from edgar import cleanup_storage

# 预览将删除的内容（1 年前）
result = cleanup_storage(days=365, dry_run=True)
print(f"将删除 {result['files_deleted']} 个文件")
print(f"将释放 {result['bytes_freed'] / 1e9:.1f} GB")

# 删除 2 年前的申报
result = cleanup_storage(days=730, dry_run=False)
print(f"已删除 {result['files_deleted']} 个旧申报")
print(f"已释放 {result['bytes_freed'] / 1e9:.1f} GB")
```

**注意**：这只会从 `filings/` 目录中删除申报。公司事实和提交不受影响。

## 完整工作流程

### 每周维护例程

```python
from edgar import analyze_storage, optimize_storage, clear_cache

# 分析存储
analysis = analyze_storage()
print(analysis)

# 如果节省的空间很大，则进行优化
if analysis.potential_savings_bytes > 5e9:  # 超过 5 GB
    print("\n正在优化存储...")
    optimize_storage(dry_run=False)

# 如果缓存很大，则清除缓存
cache_info = analysis.storage_info.by_type.get('_cache', 0)
if cache_info > 1e9:  # 超过 1 GB
    print("\n正在清除缓存...")
    clear_cache(dry_run=False)

print("\n✓ 维护完成！")
```

### 大量下载之前

在下载许多申报之前检查可用空间：

```python
from edgar import storage_info, get_filings, download_filings

# 检查当前存储
info = storage_info()
print(f"当前使用情况：{info.total_size_compressed / 1e9:.1f} GB")

# 估计下载大小（粗略估计：每个申报 50 KB）
filings = get_filings(form="10-K", filing_date="2024-01-01")
estimated_size = len(filings) * 50_000  # 每个申报 50 KB

print(f"估计下载量：{estimated_size / 1e9:.1f} GB")

# 如果有空间，则下载
if estimated_size < 10e9:  # 小于 10 GB
    download_filings(filings)
else:
    print("⚠️  大量下载 - 考虑筛选申报")
```

### 离线研究工作流程

```python
from edgar import Company, check_filing, availability_summary

# 离线研究公司
company = Company("TSLA")
filings = company.get_filings(form="10-K")

# 检查可离线使用的内容
print(availability_summary(list(filings)))

# 仅使用可用的申报
available = [f for f in filings if check_filing(f)]
for filing in available:
    print(f"✓ {filing.form} - {filing.filing_date}")
    # 处理申报...
```

### 自动清理脚本

```python
from edgar import analyze_storage, cleanup_storage, clear_cache
from datetime import datetime

def auto_cleanup(max_age_days=365, max_cache_gb=2):
    """
    根据策略自动清理。
    """
    print(f"正在运行存储清理 - {datetime.now()}")

    # 首先分析
    analysis = analyze_storage()
    print(f"当前大小：{analysis.storage_info.total_size_compressed / 1e9:.1f} GB")

    # 清除大缓存
    cache_size = sum(
        size for name, size in analysis.storage_info.by_type.items()
        if name.startswith('_')
    )
    if cache_size > max_cache_gb * 1e9:
        print(f"\n正在清除 {cache_size / 1e9:.1f} GB 缓存...")
        result = clear_cache(dry_run=False)
        print(f"✓ 已释放 {result['bytes_freed'] / 1e9:.1f} GB")

    # 删除旧申报
    print(f"\n正在删除 {max_age_days} 天前的申报...")
    result = cleanup_storage(days=max_age_days, dry_run=False)
    print(f"✓ 已删除 {result['files_deleted']} 个文件")
    print(f"✓ 已释放 {result['bytes_freed'] / 1e9:.1f} GB")

    # 最终摘要
    info = storage_info(force_refresh=True)
    print(f"\n最终大小：{info.total_size_compressed / 1e9:.1f} GB")

# 每周运行
auto_cleanup(max_age_days=365, max_cache_gb=2)
```

## 安全功能

所有破坏性操作默认为**试运行模式**以确保安全：

```python
# 默认情况下，这些都是安全的（不进行任何更改）
optimize_storage()              # 默认 dry_run=True
cleanup_storage()               # 默认 dry_run=True
clear_cache()                   # 默认 dry_run=True

# 显式启用更改
optimize_storage(dry_run=False)
cleanup_storage(dry_run=False)
clear_cache(dry_run=False)
```

## 性能说明

- **storage_info()**：结果缓存 60 秒，以避免重复的文件系统扫描
- **check_filings_batch()**：比单独检查申报快得多
- **analyze_storage()**：在大型存储目录上可能需要几秒钟

## 最佳实践

1.  **始终先试运行**：在进行更改之前预览更改
2.  **定期分析**：每周运行 `analyze_storage()` 以尽早发现问题
3.  **压缩文件**：批量下载后运行 `optimize_storage()`
4.  **清除缓存**：可以随时安全运行，缓存会自动重建
5.  **谨慎清理**：根据您的需要设置适当的 `days` 参数
6.  **监控大小**：如果进行批量下载，请定期检查 `storage_info()`

## 常见问题解答

**问：压缩文件是否仍可与库一起使用？**
答：是的！EdgarTools 透明地处理 `.gz` 文件。您不会注意到任何差异。

**问：压缩可以节省多少空间？**
答：通常在基于文本的文件（.json、.xml、.txt、.nc）上可以节省 70% 的空间。

**问：清除缓存是否安全？**
答：是的，缓存会按需自动重建。不会丢失数据。

**问：如果我不小心删除了重要的申报怎么办？**
答：可以从 SEC 重新下载申报。首先使用 `dry_run=True` 进行预览。

**问：我可以撤消 cleanup_storage() 吗？**
答：不可以，删除的文件无法恢复。首先使用试运行模式！

**问：我应该多久运行一次维护？**
答：对于大多数用户来说，每周运行 `analyze_storage()` 就足够了。建议每月进行一次优化。

**问：这会影响下载的公司事实或提交吗？**
答：`cleanup_storage()` 只影响申报。公司事实和提交将被保留。

## API 参考

有关完整的 API 详细信息，请参阅各个函数的文档字符串：

```python
help(storage_info)
help(check_filing)
help(check_filings_batch)
help(availability_summary)
help(analyze_storage)
help(optimize_storage)
help(cleanup_storage)
help(clear_cache)
```