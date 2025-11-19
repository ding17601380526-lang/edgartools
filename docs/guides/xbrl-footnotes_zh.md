# XBRL 脚注

EdgarTools 现在支持从 XBRL 文档中解析和访问脚注。脚注为财务报表中的特定事实提供了额外的背景和解释。

## 概述

在 XBRL 文档中，脚注通过结构化关系链接到事实：
- **事实** 具有唯一的 `id` 属性（例如 `id="ID_123"`）
- **脚注** 包含解释性文本并有自己的标识符
- **FootnoteArcs** 使用 XLink 引用将事实连接到脚注

EdgarTools 自动提取这些关系，使脚注可以与财务数据一起轻松访问。

## 基本用法

### 访问脚注

```python
from edgar.xbrl.parser import XBRLParser

# 解析 XBRL 实例文档
parser = XBRLParser()
with open("instance.xml") as f:
    content = f.read()
parser.parse_instance_content(content)

# 访问脚注
print(f"找到 {len(parser.footnotes)} 个脚注")

# 遍历脚注
for footnote_id, footnote in parser.footnotes.items():
    print(f"脚注 {footnote_id}: {footnote.text}")
    print(f"与事实相关：{footnote.related_fact_ids}")
```

### 查找带脚注的事实

```python
# 查找带脚注的事实
facts_with_footnotes = [
    fact for fact in parser.facts.values() 
    if fact.footnotes
]

print(f"找到 {len(facts_with_footnotes)} 个带脚注的事实")

# 显示事实详情
for fact in facts_with_footnotes[:5]:
    print(f"事实：{fact.element_id} (ID: {fact.fact_id})")
    print(f"值：{fact.value}")
    print(f"脚注：{', '.join(fact.footnotes)}")
    print()
```

## 使用 XBRL 类

XBRL 类提供了处理脚注的便捷方法：

```python
from edgar.xbrl import XBRL

# 初始化和解析
xbrl = XBRL()
xbrl.parser.parse_instance_content(content)

# 访问脚注属性
footnotes = xbrl.footnotes
print(f"文档有 {len(footnotes)} 个脚注")

# 获取特定事实 ID 的脚注
fact_footnotes = xbrl.get_footnotes_for_fact("ID_123")
for footnote in fact_footnotes:
    print(f"脚注：{footnote.text}")

# 获取所有带脚注的事实
facts_with_footnotes = xbrl.get_facts_with_footnotes()
```

## 数据模型

### 事实模型

`Fact` 模型已通过脚注支持得到增强：

```python
class Fact(BaseModel):
    element_id: str
    context_ref: str
    value: str
    unit_ref: Optional[str] = None
    decimals: Optional[Union[int, str]] = None
    numeric_value: Optional[float] = None
    footnotes: List[str] = Field(default_factory=list)  # 脚注 ID
    instance_id: Optional[int] = None
    fact_id: Optional[str] = None  # 原始 XML id 属性
```

### 脚注模型

```python
class Footnote(BaseModel):
    footnote_id: str
    text: str
    lang: Optional[str] = "en-US"
    role: Optional[str] = None
    related_fact_ids: List[str] = Field(default_factory=list)
```

## 真实世界示例

这是一个使用带脚注的申报的完整示例：

```python
from edgar import Filing
from pathlib import Path

# 获取申报并解析其 XBRL
filing = Filing(form='10-K', cik=1234567, accession_no='0001234567-23-000001')
xbrl = filing.xbrl()

# 检查文档是否有脚注
if xbrl.footnotes:
    print(f"文档包含 {len(xbrl.footnotes)} 个脚注")
    
    # 显示脚注详情
    for footnote_id, footnote in list(xbrl.footnotes.items())[:3]:
        print(f"\n脚注 ID: {footnote_id}")
        print(f"文本: {footnote.text[:100]}...")
        print(f"语言: {footnote.lang}")
        print(f"链接到 {len(footnote.related_fact_ids)} 个事实")
    
    # 在资产负债表中查找带脚注的事实
    balance_sheet = xbrl.get_statement("BalanceSheet")
    if balance_sheet:
        for item in balance_sheet.get_all_line_items():
            facts = item.get("facts", [])
            for fact in facts:
                if fact.footnotes:
                    print(f"\n{item['label']} 有脚注:")
                    for fn_id in fact.footnotes:
                        if fn_id in xbrl.footnotes:
                            print(f"  • {xbrl.footnotes[fn_id].text[:80]}...")
else:
    print("在此文档中未找到脚注")
```

## 高级用法

### 按内容筛选脚注

```python
# 查找包含特定关键字的脚注
debt_footnotes = [
    (fn_id, footnote) for fn_id, footnote in parser.footnotes.items()
    if any(keyword in footnote.text.lower() for keyword in ['debt', 'loan', 'credit'])
]

print(f"找到 {len(debt_footnotes)} 个与债务相关的脚注")
```

### 创建脚注报告

```python
from rich.console import Console
from rich.table import Table

console = Console()

# 创建脚注摘要表
table = Table(title="脚注摘要", show_header=True)
table.add_column("ID", style="cyan")
table.add_column("预览", style="white", width=60)
table.add_column("事实", style="yellow", justify="right")

for fn_id, footnote in parser.footnotes.items():
    preview = footnote.text[:60] + "..." if len(footnote.text) > 60 else footnote.text
    fact_count = str(len(footnote.related_fact_ids))
    
    table.add_row(fn_id, preview, fact_count)

console.print(table)
```

### 与财务报表交叉引用

```python
# 查找引用特定财务报表项目的脚注
def find_footnotes_for_concept(xbrl, concept_name):
    """查找与特定会计概念相关的脚注。"""
    related_footnotes = []
    
    # 查找与概念匹配的事实
    for fact_key, fact in xbrl.parser.facts.items():
        if concept_name.lower() in fact.element_id.lower():
            if fact.footnotes:
                for fn_id in fact.footnotes:
                    if fn_id in xbrl.footnotes:
                        related_footnotes.append((fact, xbrl.footnotes[fn_id]))
    
    return related_footnotes

# 示例：查找有关收入的脚注
revenue_footnotes = find_footnotes_for_concept(xbrl, "Revenue")
for fact, footnote in revenue_footnotes:
    print(f"收入事实 {fact.fact_id}: {footnote.text}")
```

## XBRL 技术细节

### XBRL 中的脚注结构

XBRL 脚注遵循 XBRL 2.1 规范：

```xml
<!-- 脚注定义 -->
<link:footnote id="fn-1" xlink:label="fn-1" 
               xlink:role="http://www.xbrl.org/2003/role/footnote" 
               xml:lang="en-US">
    <xhtml:div>
        <xhtml:span>关于事实的解释性文本。</xhtml:span>
    </xhtml:div>
</link:footnote>

<!-- 将事实链接到脚注的脚注弧 -->
<link:footnoteArc xlink:arcrole="http://www.xbrl.org/2003/arcrole/fact-footnote" 
                  xlink:from="fact-id-123" 
                  xlink:to="fn-1" 
                  xlink:type="arc"/>
```

### 支持的脚注格式

EdgarTools 处理：
- **标准脚注**，带 `id` 属性
- **XLink 脚注**，带 `xlink:label` 属性
- 脚注内的 **XHTML 内容**（自动提取文本）
- 通过 `xml:lang` 属性支持**多种语言**
- 通过 ` xlink:role` 属性支持**自定义角色**

### 命名空间处理

解析器正确处理所有标准 XBRL 命名空间：
- `http://www.xbrl.org/2003/linkbase` (link)
- `http://www.w3.org/1999/xlink` (xlink)
- `http://www.w3.org/1999/xhtml` (xhtml)
- `http://www.w3.org/XML/1998/namespace` (xml)

## 性能注意事项

- 脚注提取对 XBRL 解析的开销很小
- 在实例文档处理期间延迟解析脚注
- 事实到脚注和脚注到事实的查找都是 O(1) 操作
- 高效处理包含许多脚注的大型文档

## 错误处理

解析器可以优雅地处理常见的脚注问题：

```python
# 解析器对缺少脚注引用的警告
# 警告：“脚注弧引用了未定义的脚注：footnote_123”

# 缺少的脚注定义会被记录，但不会导致解析失败
# 格式错误的 XHTML 内容会通过后备文本提取来处理
```

## 从手动解析迁移

如果您以前是手动解析脚注：

```python
# 之前（手动解析）
import xml.etree.ElementTree as ET

def extract_footnotes_manually(xml_content):
    root = ET.fromstring(xml_content)
    footnotes = {}
    # ... 复杂的手动解析逻辑 ...
    return footnotes

# 之后（使用 EdgarTools）
from edgar.xbrl.parser import XBRLParser

parser = XBRLParser()
parser.parse_instance_content(xml_content)
footnotes = parser.footnotes  # 准备使用！
```

## API 参考

### XBRLParser.footnotes
- **类型**：`Dict[str, Footnote]`
- **描述**：将脚注 ID 映射到 Footnote 对象的字典

### XBRL.footnotes
- **类型**：`Dict[str, Footnote]`
- **描述**：提供对解析器脚注的访问的属性

### XBRL.get_footnotes_for_fact(fact_id: str)
- **参数**：`fact_id` - 要获取脚注的事实的 ID
- **返回**：`List[Footnote]` - 相关脚注的列表
- **描述**：检索链接到特定事实的所有脚注

### XBRL.get_facts_with_footnotes()
- **返回**：`Dict[str, Fact]` - 带脚注的事实的字典
- **描述**：返回所有引用脚注的事实

### Fact.footnotes
- **类型**：`List[str]`
- **描述**：引用此事实的脚注 ID 列表

### Fact.fact_id
- **类型**：`Optional[str]`
- **描述**：XML 元素的原始 `id` 属性

---

*此功能是为了支持 XBRL 2.1 脚注规范而实现的，并与所有标准 SEC XBRL 申报兼容。*
