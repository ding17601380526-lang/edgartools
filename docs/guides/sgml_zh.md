# SGML

SEC EDGAR 系统使用 SGML（标准通用标记语言）的专门子集进行监管申报。
虽然通常被称为 SGML，但它实现了一个简化版本，其中包含 SEC 特定的标签和结构。
自 20 世纪 90 年代以来，这种格式一直是 SEC 申报的支柱，之所以选择它，是因为它能够在保持一致的文档结构的同时支持结构化数据和自由格式文本。


## 了解 SGML 容器格式

您可能从 SEC 申报中看到 **全文文件 (.txt)** 或 **(.nc)** 格式而熟悉 SGML。

SEC EDGAR 系统实际上使用了两种不同的 SGML 容器格式，每种格式在申报过程中都有不同的用途：

### 完整的提交文本文件 (.txt)

.txt 格式包含 EDGAR 收到的完整提交，包括所有文档、标题和内容。这是保留确切提交内容的主要面向公众的格式。一个典型的 .txt 容器以以下内容开头：

```
<SEC-DOCUMENT>0000320193-24-000123.txt : 20241101
<SEC-HEADER>0000320193-24-000123.hdr.sgml : 20241101
<ACCEPTANCE-DATETIME>20241101060136
ACCESSION NUMBER:      0000320193-24-000123
```

.txt 容器包括：
- 完整的文档内容
- SEC 标题
- 元数据
- 所有附件和附录
- 处理时间戳

### 非公开的完整文件 (.nc)

.nc 格式用作提交清单或索引文件，包含有关申报的元数据，但不包含完整内容。此格式用于处理、验证和 SEC 内部工作流程。一个典型的 .nc 容器以以下内容开头：

```
<SUBMISSION>
<ACCESSION-NUMBER>0002002260-24-000001
<TYPE>D
<PUBLIC-DOCUMENT-COUNT>1
<ITEMS>06b
<ITEMS>3C
```

.nc 容器跟踪：
- 提交类型和状态
- 文档计数
- 报告项目
- 交叉引用信息
- 处理说明
- 特殊处理要求

### 了解 SEC 处理流程

了解这些格式之间的关系对于处理 SEC 申报至关重要：

1. 初始提交包括两种格式
2. .nc 文件首先进行验证处理
3. .txt 文件进行内容提取处理
4. 两个文件都存档以供记录
5. 公众主要访问 .txt 内容

这种双格式系统使 SEC 能够为提交处理和公众访问维护单独的处理流程，同时确保全面的记录保存和验证。



## edgartools 如何使用 SGML

该库使用 SGML 获取附件和有关申报的重要元数据。

```python
filing.attachments
```
该库将获取 SGML 文件并对其进行解析以获取附件。您将主要使用 `Filing` 类的对象和属性，而不是直接使用 SGML 文件。

```python
    @property
    def attachments(self):
        # 返回申报中的所有附件
        sgml_filing: FilingSGML = self.sgml()
        return sgml_filing.attachments
```

`sgml()` 函数将下载 SGML 文件，或者如果使用 **LocalStorage**，则从文件中读取。

## FilingSGML 类

`FilingSGML` 类用于解析 SGML 文件。它有几个方法可以获取附件和申报的文本。

### 从文件或 URL 解析 SGML

`from_source` 函数用于从源创建 `FilingSGML` 对象。源可以是表示文件名或 URL 的字符串，也可以是 `Path`

```python
sgml = FilingSGML.from_source("https://www.sec.gov/Archives/edgar/data/320193/000032019321000139/0000320193-21-000139.txt")

# 或

sgml = FilingSGML.from_source(Path("path/to/0001398344-24-000491.nc"))
```

这将解析任一 SGML 格式并返回一个 `FilingSGML` 对象。

### 获取附件

`attachments` 属性将返回一个包含 `Attachment` 的 `Attachments` 类。

```python
attachments = sgml.attachments
```

### 获取文件内容

您可以使用 `get_content` 方法获取文件内容。

```python
sgml.get_content("EX-101.INS")
```
### 获取 html

您可以使用 `html` 方法获取申报的 html。这将在 `FilingSGML:` 附件中找到主要的 HTML 文档，找到 html 并返回它。

```python
html = sgml.html()
```

### 获取 xml

您可以使用 `xml` 方法获取申报的 xml。这将在 `FilingSGML:` 附件中找到主要的 XML 文档，找到 xml 并返回它。
如果未找到 XML 文档，此函数将返回 None。

```python
sgml.xml()
```







