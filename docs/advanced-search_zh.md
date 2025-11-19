# 高级排名搜索

EdgarTools 提供基于 BM25 排名和语义结构感知的先进搜索功能。此功能专为金融文档设计，旨在帮助您快速找到最相关的信息。

## 概述

排名搜索系统提供：

- **三种排名算法**：BM25（侧重文本）、混合（文本+结构）和语义（侧重结构）
- **智能缓存**：通过自动索引缓存，重复搜索速度提高 10 倍以上
- **结构感知提升**：优先处理标题、交叉引用和网关内容
- **Agent 友好结果**：提供完整的章节上下文，便于调查和导航
- **性能优化**：从缓存中即时获取结果，最大限度地减少内存开销

## 快速开始

```python
from edgar import Company
from edgar.documents.search import DocumentSearch

# 获取一份文件
company = Company("AAPL")
filing = company.get_filings(form="10-K").latest(1)

# 创建搜索接口
document = filing.document
searcher = DocumentSearch(document)

# 带排名的搜索
results = searcher.ranked_search(
    query="revenue growth",
    algorithm="hybrid",
    top_k=5
)

# 访问结果
for result in results:
    print(f"分数: {result.score:.3f}")
    print(f"章节: {result.section}")
    print(f"摘要: {result.snippet}")
```

## 排名算法

### BM25 (最适合精确术语匹配)

BM25 是一种概率检索函数，它根据词频和逆文档频率对文档进行排名。它非常适合查找金融术语和概念的精确匹配。

```python
results = searcher.ranked_search(
    query="operating expenses depreciation",
    algorithm="bm25",
    top_k=10
)
```

**最适合：**
- 查找特定的金融术语
- 精确短语匹配
- 传统关键词搜索

**参数：**
- `k1` (默认值: 1.5): 控制词频饱和度
- `b` (默认值: 0.75): 控制文档长度归一化

### 混合 (推荐用于大多数用例)

混合算法结合了 BM25 文本匹配和语义结构提升。它理解文档结构并提升：

- **标题和章节标记** (例如，“项目 1A - 风险因素”)
- **交叉引用** (例如，“参见项目 7 进行讨论”)
- **网关内容** (摘要、概述、介绍)
- **表格和 XBRL 数据** (结构化财务信息)

```python
results = searcher.ranked_search(
    query="cybersecurity risks",
    algorithm="hybrid",
    top_k=5
)
```

**最适合：**
- 通用搜索
- 查找用于调查的网关内容
- 平衡精确匹配与结构重要性
- 代理/LLM 工作流

**权重 (可自定义)：**
- `bm25_weight` (默认值: 0.8): 文本匹配的权重
- `semantic_weight` (默认值: 0.2): 结构提升的权重

### 语义 (最适合结构导航)

语义排名优先考虑文档结构，而不进行文本匹配。它查找结构上重要的部分，无论查询术语如何。

```python
results = searcher.ranked_search(
    query="business overview",
    algorithm="semantic",
    top_k=5
)
```

**最适合：**
- 理解文档组织
- 查找章节边界
- 结构导航
- 概述和摘要内容

## 高级搜索选项

### 特定章节搜索

将搜索限制在特定章节：

```python
results = searcher.ranked_search(
    query="supply chain risks",
    in_section="Risk Factors",
    top_k=5
)
```

### 章节权重提升

提高特定章节中匹配项的权重：

```python
results = searcher.ranked_search(
    query="revenue recognition",
    algorithm="hybrid",
    boost_sections=["MD&A", "Critical Accounting Policies"],
    top_k=5
)
```

### 节点类型过滤

仅搜索特定节点类型：

```python
from edgar.documents.types import NodeType

results = searcher.ranked_search(
    query="financial data",
    node_types=[NodeType.TABLE, NodeType.XBRL],
    top_k=5
)
```

## 处理结果

每个结果包含：

```python
result.score           # 相关性得分（越高越相关）
result.snippet         # 简短文本摘要（前200个字符）
result.section         # 部分名称（例如，“风险因素”）
result.node            # 原始文档节点
result.context         # 完整文本上下文（最多500个字符）
```

### 访问完整上下文

对于代理工作流，结果包括完整的章节访问：

```python
results = searcher.ranked_search("AI strategy", algorithm="hybrid")

for result in results:
    # 访问完整章节进行调查
    if hasattr(result, '_section_obj') and result._section_obj:
        section = result._section_obj
        full_text = section.text()

        # 导航章节结构
        for child in section.children:
            # 处理子章节
            pass
```

## 性能与缓存

### 缓存工作原理

EdgarTools 自动缓存搜索索引，以实现快速重复搜索：

1. **实例缓存**：为同一 DocumentSearch 会话存储引擎
2. **全局缓存**：跨文档存储索引（内存 + 磁盘）
3. **LRU 淘汰**：自动管理内存（默认：10 个缓存索引）
4. **TTL 过期**：24 小时后自动清理

### 缓存性能

典型加速效果：

```python
import time

# 首次搜索（冷缓存）- 构建索引
start = time.perf_counter()
results1 = searcher.ranked_search("revenue", algorithm="bm25")
cold_time = time.perf_counter() - start  # ~0.5s

# 第二次搜索（热缓存）- 使用缓存索引
start = time.perf_counter()
results2 = searcher.ranked_search("revenue", algorithm="bm25")
warm_time = time.perf_counter() - start  # ~0.05s

# 快 10 倍！
```

### 缓存统计

监控缓存性能：

```python
stats = searcher.get_cache_stats()

print(f"缓存命中: {stats['global_cache_stats']['cache_hits']}")
print(f"缓存未命中: {stats['global_cache_stats']['cache_misses']}")
print(f"命中率: {stats['global_cache_stats']['hit_rate']:.1%}")
print(f"内存使用: {stats['global_cache_stats']['memory_size_mb']:.2f} MB")
```

### 缓存管理

```python
# 仅清除实例缓存
searcher.clear_cache(memory_only=True)

# 清除所有缓存（内存 + 磁盘）
searcher.clear_cache(memory_only=False)

# 禁用缓存（用于测试）
searcher = DocumentSearch(document, use_cache=False)
```

### 自定义缓存配置

```python
from edgar.documents.ranking.cache import SearchIndexCache, set_search_cache

# 创建自定义缓存
cache = SearchIndexCache(
    memory_cache_size=20,      # 在内存中存储 20 个索引
    disk_cache_enabled=True,   # 启用磁盘持久化
    ttl_hours=48              # 缓存保留 48 小时
)

# 设置为全局缓存
set_search_cache(cache)
```

## 最佳实践

### 选择合适的算法

| 用例 | 算法 | 原因 |
|----------|-----------|-----|
| 查找特定术语 | BM25 | 精确文本匹配 |
| 一般文档搜索 | 混合 | 平衡文本 + 结构 |
| 理解文档结构 | 语义 | 纯粹关注结构 |
| 代理/LLM 工作流 | 混合 | 查找网关内容 |
| 财务术语查找 | BM25 | 最适合精确匹配 |

### 性能提示

1. **使用缓存**（默认启用）进行重复搜索
2. 大多数用例**使用混合算法**（效果最佳）
3. **按章节筛选**以减少搜索空间
4. **限制 top_k** 到所需结果（默认值：10）
5. **监控缓存统计信息**以优化缓存大小

### 代理工作流

对于调查文档的 AI 代理：

```python
# 步骤 1：查找相关章节
results = searcher.ranked_search(
    query="气候风险披露",
    algorithm="hybrid",
    top_k=3
)

# 步骤 2：调查完整章节
for result in results:
    if result._section_obj:
        section = result._section_obj

        # 阅读完整章节
        full_content = section.text()

        # 导航子章节
        for subsection in section.children:
            # 分层处理
            pass
```

## API 参考

### DocumentSearch

```python
DocumentSearch(document, use_cache=True)
```

为文档创建搜索接口。

**参数：**
- `document`：已解析的 SEC 文档
- `use_cache` (bool)：启用索引缓存（默认值：True）

### ranked_search()

```python
searcher.ranked_search(
    query: str,
    algorithm: str = "hybrid",
    top_k: int = 10,
    node_types: Optional[List[NodeType]] = None,
    in_section: Optional[str] = None,
    boost_sections: Optional[List[str]] = None
) -> List[SearchResult]
```

执行基于 BM25 排序的排名搜索。

**参数：**
- `query`：搜索查询字符串
- `algorithm`：排名算法（"bm25"、"hybrid"、"semantic"）
- `top_k`：返回的最大结果数（默认值：10）
- `node_types`：限制为特定的节点类型（可选）
- `in_section`：限制为特定的章节（可选）
- `boost_sections`：在排名中提升的章节（可选）

**返回：**
- 包含分数和上下文的 `SearchResult` 对象列表

### get_cache_stats()

```python
searcher.get_cache_stats() -> Dict[str, Any]
```

获取缓存性能统计信息。

**返回：**
- 包含缓存指标的字典：
  - `memory_entries`：内存中的索引
  - `disk_entries`：磁盘上的索引
  - `cache_hits`：总缓存命中次数
  - `cache_misses`：总缓存未命中次数
  - `hit_rate`：缓存命中率（0-1）
  - `memory_size_mb`：内存使用量（MB）

### clear_cache()

```python
searcher.clear_cache(memory_only: bool = False)
```

清除搜索缓存。

**参数：**
- `memory_only`：如果为 True，则只清除内存缓存（默认值：False）

## 示例

请参阅 [ranking_search_examples.py](../examples/ranking_search_examples.py) 获取全面的示例，包括：

1. 基本 BM25 排序搜索
2. 结构化提升的混合搜索
3. 语义结构搜索
4. 特定章节搜索
5. 章节提升
6. 缓存性能演示
7. 代理友好的工作流程
8. 算法比较
9. 禁用缓存
10. 缓存管理

## 从旧搜索迁移

如果您目前正在使用基本的 `search()` 方法：

### 旧方法（基本文本搜索）

```python
results = searcher.search(
    query="revenue",
    mode=SearchMode.TEXT,
    limit=10
)
```

### 新方法（排序搜索）

```python
results = searcher.ranked_search(
    query="revenue growth trends",
    algorithm="hybrid",
    top_k=10
)
```

**优点：**
- 相关性分数（不仅仅是存在/不存在）
- 结构感知提升
- 财务文档的更好结果
- 缓存速度提高 10 倍
- 完整的章节上下文

**注意：** 旧的 `search()` 方法仍可用于向后兼容。

## 故障排除

### 缓存不工作

检查是否启用了缓存：

```python
searcher = DocumentSearch(document, use_cache=True)  # 确保 use_cache=True
```

### 内存问题

减小缓存大小：

```python
from edgar.documents.ranking.cache import SearchIndexCache, set_search_cache

cache = SearchIndexCache(memory_cache_size=5)  # 从默认值 10 减小
set_search_cache(cache)
```

或者禁用磁盘缓存：

```python
cache = SearchIndexCache(disk_cache_enabled=False)
set_search_cache(cache)
```

### 首次搜索速度慢

首次搜索会构建索引（0.2-1.0 秒，具体取决于文档大小）。后续搜索是即时的（约 0.05 秒）。

这是正常且预期的行为 - 索引会缓存以供将来搜索使用。

## 技术细节

### BM25 算法

EdgarTools 使用 Okapi BM25 变体，默认参数如下：
- k1 = 1.5 (词频饱和度)
- b = 0.75 (长度归一化)

这些参数针对金融文档进行了优化。

### 缓存策略

- **内存缓存**: LRU 淘汰策略，可配置大小（默认：10）
- **磁盘缓存**: 在 `~/.edgar_cache/search/` 中进行 Pickle 序列化
- **TTL**: 默认 24 小时（可配置）
- **索引数据**: 分词语料库 + 参数（每个索引约 5MB）

### 语义增强

结构感知增强使用：
- 节点类型评分（标题 > 文本 > 等）
- 语义类型检测（项目标题、章节标题）
- 交叉引用检测（“参见项目 X”的正则表达式模式）
- 位置重要性（靠前的章节排名更高）

## 另请参阅

- [文档解析](parsing-filing-data.md)
- [XBRL 查询](xbrl-querying.md)
- [示例](../examples/ranking_search_examples.py)
