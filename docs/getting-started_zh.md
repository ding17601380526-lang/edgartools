# Edgartools

欢迎使用 **edgartools**，这是在 Python 中处理 SEC 备案的最简单方法



# 入门

---

## 1. 安装
```bash
pip install edgartools
```
由于发布频繁，建议使用 `pip install -U edgartools` 来获取新功能和错误修复。
尽管如此，我们仍努力保持 API 稳定和向后兼容。

如果您更喜欢 **uv** 而不是 **pip**，可以使用以下命令：

```bash
uv pip install edgartools
```

## 2. 导入 edgar

使用该库的主要方式是使用 `from edgar import *` 导入所有内容。这将使您能够访问所需的大部分函数和类。

```
from edgar import *
```

如果您喜欢最小化导入，可以使用以下内容：


## 3. 设置您的身份

在访问 SEC Edgar API 之前，您需要设置用于访问 Edgar 的身份。
这通常是您的**姓名**和**电子邮件**，但您也可以只使用电子邮件。

您可以在开始使用该库之前在 Python 中设置您的身份。

### 在 Python 中设置您的身份
```python
from edgar import *
set_identity("mike.mccalum@indigo.com")
```

### 使用环境变量设置您的身份
您还可以使用环境变量设置您的身份。如果您在脚本或笔记本中使用该库，这将非常有用。

```bash 
export EDGAR_IDENTITY="mike.mccalum@indigo.com"
```