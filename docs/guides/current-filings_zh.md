# 处理当前备案

## 概述

当前备案是指公司向 SEC 提交的最新文件，它们会随着公司提交报告而实时更新。本指南将向您展示如何使用 edgartools 访问、过滤和高效处理当前备案。

## 快速入门

### 基本用法

```python
from edgar import get_current_filings

# 获取最新备案（默认：100 份备案）
current = get_current_filings()
print(f"找到 {len(current)} 份最新备案")

# 显示前几份备案
for filing in current[:5]:
    print(f"{filing.form}: {filing.company} - {filing.filing_date}")
```

**输出：**
```plaintext
找到 100 份最新备案
8-K: Apple Inc. - 2025-01-14
10-Q: Microsoft Corporation - 2025-01-14
4: BEZOS JEFFREY P - 2025-01-14
13F-HR: Berkshire Hathaway Inc - 2025-01-14
S-3: Tesla, Inc. - 2025-01-14
```

### 按表格类型过滤

```python
# 仅获取 8-K 表格的当前事件
current_8k = get_current_filings(form='8-K')

# 仅获取内部交易表格（表格 3、4、5）
current_insider = get_current_filings(form='4')

# 获取季度和年度报告
current_reports = get_current_filings(form='10-K')
```

## 了解当前备案

### 什么是当前备案？

当前备案是指公司向 SEC 提交的最新文件，通常在工作时间每隔几分钟更新一次。它们包括：

- **表格 8-K**：当前事件和公司变更
- **表格 3、4、5**：内部交易
- **10-K/10-Q**：年度和季度报告
- **13F**：机构投资经理持股
- **S-1、S-3**：注册声明
- **以及更多...**

### 分页系统

当前备案以分页形式提供，以管理大量数据：

```python
# 默认：获取前 100 份备案
current = get_current_filings(page_size=100)

# 每页获取更多备案（最多 100 份）
current = get_current_filings(page_size=80)

# 导航到下一页
next_page = current.next()
if next_page:
    print(f"下一页有 {len(next_page)} 份备案")
```

## 核心功能

### `get_current_filings()`

获取一页当前备案，并带有过滤选项。

```python
def get_current_filings(form: str = '', 
                       owner: str = 'include', 
                       page_size: int = 100) -> CurrentFilings:
```

**参数：**
- `form` (str)：按表格类型过滤（例如，“8-K”、“10-K”、“4”）
- `owner` (str)：所有者过滤器 - “include”、“exclude”或“only”
- `page_size` (int)：每页备案数量（10、20、40、80 或 100）

**返回：** 具有分页功能的 `CurrentFilings` 对象

### `iter_current_filings_pages()`

迭代器，生成当前备案页面，直到耗尽。

```python
from edgar import iter_current_filings_pages

# 逐页处理所有当前 8-K 备案
for page in iter_current_filings_pages(form="8-K"):
    print(f"正在处理 {len(page)} 份 8-K 备案")
    
    for filing in page:
        # 处理每份备案
        print(f"  {filing.company}: {filing.filing_date}")
    
    # 演示目的，在前几页后中断
    if page.current_page >= 3:
        break
```

### `get_all_current_filings()`

通过自动迭代所有页面获取所有当前备案。

```python
from edgar import get_all_current_filings

# 获取所有当前表格 4 备案（可能数千份）
all_form4 = get_all_current_filings(form="4")
print(f"表格 4 备案总数：{len(all_form4)}")

# 获取所有当前备案（无表格过滤器）
all_current = get_all_current_filings()
print(f"当前备案总数：{len(all_current)}")
```

**⚠️ 性能说明：** 此函数下载所有可用的当前备案，这可能涉及数千份文档。请使用适当的过滤器。

## 过滤选项

### 按表格类型

```python
# 特定表格类型
form_8k = get_current_filings(form="8-K")
form_10k = get_current_filings(form="10-K") 
form_4 = get_current_filings(form="4")

# 表格系列也适用
quarterly_reports = get_current_filings(form="10-Q")
```

### 按所有者类型

控制是否包含投资经理的备案：

```python
# 包含所有备案（默认）
all_filings = get_current_filings(owner="include")

# 排除所有权备案（例如，表格 4、144）
public_only = get_current_filings(owner="exclude")

# 仅所有权备案（例如，表格 4、144）
managers_only = get_current_filings(owner="only")
```

### 按页面大小

选择每次请求获取多少备案：

```python
# 小批量，用于快速处理
small_batch = get_current_filings(page_size=20)

# 大批量，提高效率
large_batch = get_current_filings(page_size=100)  # 最大值
```

## 实际示例

### 示例 1：监控近期 8-K 事件

```python
from edgar import get_all_current_filings
from datetime import datetime

def monitor_current_events():
    """监控近期 8-K 备案中的重大事件。"""
    
    # 获取近期 8-K 备案
    current_8k = get_all_current_filings(form="8-K")
    
    print(f"📈 正在监控 {len(current_8k)} 份近期 8-K 备案")
    print(f"上次更新时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 60)
    
    for filing in current_8k:
        # 显示关键信息
        print(f"{filing.company}")
        print(f"  表格：{filing.form}")
        print(f"  备案日期：{filing.filing_date}")
        print(f"  URL：{filing.document_url}")
        print()

monitor_current_events()
```

### 示例 2：跟踪内部交易活动

```python
from edgar import get_all_current_filings
import pandas as pd

def analyze_insider_activity():
    """分析当前内部交易模式。"""
    
    # 获取所有当前表格 4 备案
    print("📊 正在下载所有当前表格 4 备案...")
    insider_filings = get_all_current_filings(form="4")
    
    print(f"找到 {len(insider_filings)} 份内部交易备案")
    
    # 转换为 DataFrame 进行分析
    df = insider_filings.to_pandas()
    
    # 按公司分析
    company_counts = df['company'].value_counts().head(10)
    
    print("\n🏢 按备案量排名前 10 的公司：")
    for company, count in company_counts.items():
        print(f"  {company}: {count} 份备案")
    
    # 按备案日期分析
    daily_counts = df['filing_date'].value_counts().sort_index()
    
    print(f"\n📅 每日备案数量（最近 {len(daily_counts)} 天）：")
    for date, count in daily_counts.tail(7).items():
        print(f"  {date}: {count} 份备案")
    
    return df

# 运行分析
insider_df = analyze_insider_activity()
```

### 示例 3：实时备案 Feed

```python
from edgar import get_current_filings
import time

def real_time_filing_feed(max_iterations=10):
    """创建新的备案的实时 Feed。"""
    
    seen_filings = set()
    iteration = 0
    
    print("🔄 正在启动实时备案 Feed...")
    print("按 Ctrl+C 停止\n")
    
    try:
        while iteration < max_iterations:
            # 获取最新备案
            current = get_current_filings(page_size=20)
            new_filings = []
            
            for filing in current:
                filing_id = filing.accession_no
                if filing_id not in seen_filings:
                    new_filings.append(filing)
                    seen_filings.add(filing_id)
            
            if new_filings:
                print(f"🆕 检测到 {len(new_filings)} 份新备案：")
                for filing in new_filings:
                    print(f"  {filing.form}: {filing.company}")
                print()
            else:
                print("⏳ 未找到新备案，正在等待...")
            
            # 下次检查前等待
            time.sleep(30)  # 每 30 秒检查一次
            iteration += 1
            
    except KeyboardInterrupt:
        print("\n✋ 用户停止 Feed")

# 运行 Feed（演示目的，限制迭代次数）
real_time_filing_feed()
```

## 性能注意事项

### 内存使用

```python
# 内存高效：逐页处理
total_processed = 0
for page in iter_current_filings_pages(form="8-K"):
    # 处理此页
    total_processed += len(page)
    
    # 页面超出范围，内存被释放
    print(f"已处理 {total_processed} 份备案总数")

# 内存密集型：一次性加载所有
all_filings = get_all_current_filings()  # 可能会占用大量内存
```

### 网络效率

```python
# 高效：较大的页面大小减少请求
efficient = get_current_filings(page_size=100)  # 1 次请求

# 效率较低：较小的页面意味着更多请求  
less_efficient = get_current_filings(page_size=10)  # 相同数据可能需要 10 次请求
```

### 速率限制

SEC 施加了速率限制，因此请避免快速连续请求：

```python
import time

# 良好：请求之间自然间隔
for page in iter_current_filings_pages():
    # 处理页面
    time.sleep(0.1)  # 短暂暂停

# 不良：快速请求（可能会达到速率限制）
for i in range(100):
    page = get_current_filings()  # 不要这样做！
```

## 选择正确的功能

### 在以下情况下使用 `get_current_filings()`：
- ✅ 您想要快速获取近期备案样本
- ✅ 在您自己的界面中构建分页
- ✅ 内存使用是一个问题
- ✅ 您只需要第一页或前两页

### 在以下情况下使用 `iter_current_filings_pages()`：
- ✅ 您想处理所有备案但控制内存使用
- ✅ 您需要逐页处理逻辑
- ✅ 您想限制处理的总页数
- ✅ 构建流式或增量处理

### 在以下情况下使用 `get_all_current_filings()`：
- ✅ 您需要完整的数据集进行分析
- ✅ 内存使用不是限制
- ✅ 您想转换为 pandas DataFrame
- ✅ 构建批量分析或报告

## 错误处理

### 常见问题和解决方案

```python
from edgar import get_current_filings
import time

def robust_current_filings(form="", max_retries=3):
    """获取带有错误处理功能的当前备案。"""
    
    for attempt in range(max_retries):
        try:
            return get_current_filings(form=form)
            
        except ConnectionError as e:
            print(f"⚠️ 连接错误（尝试 {attempt + 1}）：{e}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # 指数退避
            else:
                raise
                
        except Exception as e:
            print(f"❌ 意外错误：{e}")
            raise

# 用法
try:
    filings = robust_current_filings(form="8-K")
    print(f"✅ 成功检索到 {len(filings)} 份备案")
except Exception as e:
    print(f"💥 获取备案失败：{e}")
```

## 最佳实践

### 1. 使用适当的过滤器

```python
# 良好：特定过滤减少数据并提高性能
insider_filings = get_current_filings(form="4")
corporate_events = get_current_filings(form="8-K")

# 可以：通用但处理更多数据
all_filings = get_current_filings()
```

### 2. 正确处理分页

```python
# 良好：在处理下一页之前检查 None
current_page = get_current_filings()
while current_page is not None:
    # 处理当前页
    for filing in current_page:
        print(f"正在处理 {filing.company}")
    
    # 获取下一页
    current_page = current_page.next()

# 不良：假设 next() 总是返回数据
# 这可能会导致无限循环或错误
```

### 3. 尊重 SEC 资源

```python
# 良好：以合理的批量处理并暂停
for page in iter_current_filings_pages(page_size=100):
    # 处理页面
    time.sleep(0.1)  # 短暂暂停

# 良好：尽可能缓存结果
cached_filings = get_all_current_filings(form="8-K")
# 重复使用 cached_filings 而不是重新下载
```

## 常见用例

### 研究和分析
- **市场监控**：监控 8-K 备案以获取重大事件
- **内部人跟踪**：分析表格 4 模式以获取交易见解  
- **合规性监控**：跟踪公司间的备案合规性

### 应用程序开发
- **备案警报**：为特定表格类型构建通知
- **数据管道**：将当前备案集成到更大的工作流程中
- **仪表板 Feed**：为实时备案显示提供支持

### 学术研究
- **事件研究**：分析市场对备案事件的反应
- **披露分析**：研究时间安排和内容模式
- **监管合规性**：研究备案行为模式

## 总结

当前备案提供对最新 SEC 文件的实时访问，从而能够立即分析公司事件、内部交易和监管提交。三个主要功能为不同的用例提供了灵活性：

- **`get_current_filings()`**：单页访问，带分页控制
- **`iter_current_filings_pages()`**：内存高效的逐页迭代  
- **`get_all_current_filings()`**：批量访问完整的当前备案数据集

选择最适合您的内存限制、处理要求和分析目标的方法。

## 后续步骤

- **指南**：[处理备案](working-with-filing.md)
- **API 参考**：[备案 API](../api/filings.md)
