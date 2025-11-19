# 安装

在几分钟内开始使用 edgartools。本指南涵盖了所有安装方法和系统要求。

## 系统要求

- **Python**：3.8 或更高版本

## 快速安装

### 使用 pip（推荐）

```bash
pip install edgartools
```

获取最新功能和错误修复：

```bash
pip install -U edgartools
```

### 使用 uv（快速替代方案）

```bash
uv pip install edgartools
```

## 开发安装

如果您想贡献或使用最新的开发版本：

```bash
# 克隆存储库
git clone https://github.com/dgunning/edgartools.git
cd edgartools

# 以开发模式安装
pip install -e .

# 或使用开发依赖项
pip install -e ".[dev]"
```

## 验证安装

通过运行这个简单的命令来测试您的安装：

```python
from edgar import get_filings
print("EdgarTools 安装成功！")
```

预期输出：
```plaintext
EdgarTools 安装成功！
```

如果您看到此消息，则表示您的安装成功。

如果您看到 `ImportError: cannot import name 'get_filings' from 'edgar'`，则您可能安装了另一个名为 **edgar** 而不是 **edgartools** 的软件包。
如果遇到此错误，请卸载冲突的软件包并重新安装 edgartools：

```bash
pip uninstall edgar
pip install edgartools
```

## 设置您的身份

在使用 edgartools 之前，您必须设置您的身份以符合 SEC 的要求：

### 方法 1：在 Python 代码中

```python
from edgar import set_identity

# 使用您的姓名和电子邮件
set_identity("John Doe john.doe@company.com")

# 或者只使用您的电子邮件
set_identity("john.doe@company.com")
```

### 方法 2：环境变量

设置 `EDGAR_IDENTITY` 环境变量：

**Linux/macOS：**
```bash
export EDGAR_IDENTITY="John Doe john.doe@company.com"
```

**Windows：**
```cmd
set EDGAR_IDENTITY=John Doe john.doe@company.com
```

**Windows PowerShell：**
```powershell
$env:EDGAR_IDENTITY = "John Doe john.doe@company.com"
```

## 可选依赖项

要获得增强的功能，请安装这些可选软件包：

## 故障排除

### 常见问题

#### ImportError: No module named 'edgar'

**问题**：软件包未正确安装
**解决方案**：
```bash
pip uninstall edgar
pip install --force-reinstall edgartools
```

#### SEC 身份错误

**问题**：未设置身份
**解决方案**：请遵循上面的[设置您的身份](#setting-your-identity)部分

#### Windows 上的权限错误

**问题**：权限不足
**解决方案**：以管理员身份运行或使用 `--user` 标志：
```bash
pip install --user edgartools
```

#### SSL 证书错误

**问题**：公司防火墙或代理
**解决方案**：为您的代理配置 pip：
```bash
pip install --trusted-host pypi.org --trusted-host pypi.python.org edgartools
```

#### 大型数据集的内存问题

**问题**：内存不足错误
**解决方案**：
- 增加系统内存
- 使用数据分块技术
- 分小批量处理数据

### 获取帮助

如果您遇到问题：

1.  **搜索现有问题**：[GitHub 问题](https://github.com/dgunning/edgartools/issues)
2.  **创建新问题**：包括 Python 版本、操作系统和错误消息
3.  **加入社区**：讨论和支持渠道

## 虚拟环境设置

对于隔离的开发，请使用虚拟环境：

### 使用 venv (Python 3.8+)

```bash
# 创建虚拟环境
python -m venv edgar-env

# 激活 (Linux/macOS)
source edgar-env/bin/activate

# 激活 (Windows)
edgar-env\Scripts\activate

# 安装 edgartools
pip install edgartools

# 完成后停用
deactivate
```


## 性能优化

为获得最佳性能：

1.  **使用本地存储** 在本地下载和使用 SEC 申报
3.  查询大型数据集时**设置合理的限制**
4.  **使用筛选**减少数据传输

## 后续步骤

安装后：

1.  **阅读[快速入门指南](quickstart.md)** 进行您的首次分析
2.  **查看[API 参考](api/company.md)** 获取详细文档

## 安全注意事项

- **切勿将您的身份**提交到版本控制
- **为生产部署使用环境变量**
- **遵守 SEC 速率限制**以避免被阻止
- **保持您的安装更新**以获取安全补丁

## 许可证

EdgarTools 根据 MIT 许可证发布。有关详细信息，请参阅 [LICENSE](https://github.com/dgunning/edgartools/blob/main/LICENSE)