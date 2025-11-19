# 附件

一旦您拥有 `Filing` 实例，您就可以使用 `attachments` 属性访问备案的附件。

```python
filing.attachments
```

![附件](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/attachments.png)

### 按索引获取附件
您可以使用 `[]` 运算符并使用附件的 `Seq` 号码按索引获取附件。
主要备案文档始终位于索引 **1**，通常是 HTML 或 XML。

```python
attachment = filing.attachments[1]
attachment
```

![附件](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/snowflake-attachments.png)


### 查看附件

您可以使用 `view()` 方法在浏览器中查看附件。如果附件是文本或 html 文件，则此方法有效。

```python
attachment.view()
```
![附件](https://raw.githubusercontent.com/dgunning/edgartools/main/docs/images/view-attachment.png)

这将提取附件的文本并在控制台中渲染。如果您需要获取文本，请使用 `text()` 方法。

### 获取附件的文本内容

您可以使用 `text()` 函数获取附件的文本内容。

```python
text = attachment.text()
print(text)
```

这将打印附件的文本内容。

### 将 HTML 附件转换为 Markdown

您可以使用 `markdown()` 方法将 HTML 附件转换为 Markdown 格式。

```python
# 将单个 HTML 附件转换为 Markdown
attachment = filing.attachments[1]  # 获取主要文档
if attachment.is_html():
    markdown_content = attachment.markdown()
    print(markdown_content)
```

`markdown()` 方法对于非 HTML 附件返回 `None`，因此您可以安全地在任何附件上调用它。

#### 分页符分隔符支持

`markdown()` 方法支持可选的分页符分隔符，以帮助您理解文档结构：

```python
# 使用分页符分隔符进行转换
attachment = filing.attachments[1]
markdown_with_breaks = attachment.markdown(include_page_breaks=True)

# 分页符显示为：{1}------------------------------------------------
# 其中数字表示页码
```

当 `include_page_breaks=True` 时，markdown 将在页面边界处包含分隔符，格式如下：
- `{0}------------------------------------------------` 在文档开头
- `{1}------------------------------------------------` 在第二页内容之前
- `{2}------------------------------------------------` 在第三页内容之前
- 以此类推...

##### 自定义页码

您可以使用 `start_page_number` 参数控制分页符标记的起始页码：

```python
# 从 1 开始页码（而不是 0）
attachment = filing.attachments[1]
markdown_with_breaks = attachment.markdown(include_page_breaks=True, start_page_number=1)

# 这将生成：{1}------------------------------------------------, {2}------------------------------------------------, 等。

# 从 5 开始页码
markdown_with_breaks = attachment.markdown(include_page_breaks=True, start_page_number=5)

# 这将生成：{5}------------------------------------------------, {6}------------------------------------------------, 等。
```

当您希望将页码与外部文档编号对齐，或者在处理属于较大集合的文档时，这特别有用。

### 批量 Markdown 转换

您可以一次性将备案中的所有 HTML 附件转换为 Markdown：

```python
# 转换所有 HTML 附件（不带分页符）
markdown_dict = filing.attachments.markdown()

# 转换所有 HTML 附件（带分页符）
markdown_dict = filing.attachments.markdown(include_page_breaks=True)

# 转换所有 HTML 附件（带分页符，从第 1 页开始）
markdown_dict = filing.attachments.markdown(include_page_breaks=True, start_page_number=1)

# 结果是一个字典：{"filename.htm": "markdown content", ...}
for filename, content in markdown_dict.items():
    print(f"--- {filename} ---")
    print(content[:500])  # 显示前 500 个字符
```

### 保存 Markdown 内容

您可以将 Markdown 内容保存到文件中：

```python
# 保存单个附件的 Markdown
attachment = filing.attachments[1]
markdown_content = attachment.markdown()
if markdown_content:
    with open(f"{attachment.document}.md", "w") as f:
        f.write(markdown_content)

# 将所有 HTML 附件保存为 Markdown 文件
markdown_dict = filing.attachments.markdown()
for doc_name, markdown_content in markdown_dict.items():
    # 删除扩展名并添加 .md
    base_name = doc_name.rsplit('.', 1)[0]
    with open(f"{base_name}.md", "w") as f:
        f.write(markdown_content)
```


### 下载附件

您可以使用 `download()` 方法下载附件。这会将附件下载到当前工作目录。

```python
attachment.download('/path/to/download')
```

如果路径是目录，附件将使用原始文件名下载到该目录。

如果路径是文件，附件将下载到该文件。这允许您重命名附件。

如果您不提供路径，附件的内容将作为字符串返回。




