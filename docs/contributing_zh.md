# 贡献 EdgarTools

感谢您对贡献 EdgarTools 的兴趣！这个开源项目在社区贡献下蓬勃发展，我们感谢您提供的任何帮助。🎉

## 贡献方式

### 💝 支持项目

如果您觉得 EdgarTools 有用，请考虑支持其开发：

<a href="https://www.buymeacoffee.com/edgartools" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="给我买杯咖啡" style="height: 40px !important;width: 144px !important;" >
</a>

您的支持有助于维护和改进 EdgarTools，确保它对所有人免费和开源。

### 🐛 报告错误

如果您遇到错误：

1.  检查 [GitHub Issues](https://github.com/dgunning/edgartools/issues) 中是否已报告
2.  如果没有，[打开一个新问题](https://github.com/dgunning/edgartools/issues/new/choose)

请包含：

1.  清晰的标题和描述
2.  重现步骤
3.  预期行为与实际行为
4.  环境详细信息（操作系统、Python 版本、EdgarTools 版本）

### 💡 建议功能

有改进的想法吗？
- 使用“功能请求”模板打开一个问题
- 清晰地描述您的想法
- 解释为什么它会有益
- 包含任何实现想法

### 📝 改进文档

帮助我们改进文档：
- 修复拼写错误或不清晰的解释
- 添加示例和用例
- 改进 API 文档
- 翻译文档

### 🔧 编写代码

准备好编写代码了吗？以下是方法：

1.  找到要处理的问题（或创建一个）
2.  在问题评论中讨论重大更改
3.  遵循下面的开发工作流程

### 🎓 分享专业知识

您的领域知识很有价值！
- 分享有关 SEC 备案、XBRL 或财务分析的见解
- 帮助回答问题
- 审查拉取请求
- 撰写教程或博客文章

## 开发设置

EdgarTools 使用 [Hatch](https://hatch.pypa.io/) 进行项目管理。

### 1. Fork & 克隆

```bash
# 在 GitHub 上 Fork，然后：
git clone https://github.com/<您的用户名>/edgartools.git
cd edgartools
```

### 2. 安装 Hatch

如果您没有 Hatch，请遵循 [官方安装指南](https://hatch.pypa.io/latest/install/)。

### 3. 设置环境

```bash
# 激活开发环境
hatch shell
```

这将安装所有依赖项，包括开发工具。

## 开发工作流程

### 1. 创建分支

```bash
git checkout main
git pull origin main
git checkout -b feature/your-feature-name
```

使用描述性分支名称，例如：
- `fix/filing-parsing-error`
- `feature/insider-transaction-api`
- `docs/improve-xbrl-examples`

### 2. 进行更改

- 最大行长：150 个字符
- 使用类型注释
- 为公共函数包含文档字符串
- 为新功能编写测试

### 3. 格式化和 Lint

```bash
# 格式化代码
hatch run ruff format .

# 检查 Lint
hatch run lint

# 类型检查
hatch run pyright
```

### 4. 测试

```bash
# 运行带覆盖率的测试
hatch run cov

# 运行特定测试
hatch run pytest tests/test_file.py::test_function
```

确保：
- 所有测试通过
- 覆盖率不下降
- 新功能有测试

### 5. 提交

使用清晰、规范的提交消息：

```bash
git add .
git commit -m "feat: 添加对 Form 13F 解析的支持"
```

提交消息前缀：
- `feat:` - 新功能
- `fix:` - 错误修复
- `docs:` - 文档更改
- `test:` - 测试添加/更改
- `refactor:` - 代码重构
- `style:` - 代码样式更改
- `chore:` - 维护任务

### 6. 推送和拉取请求

```bash
git push origin feature/your-feature-name
```

然后在 GitHub 上：

1.  向 `main` 分支打开拉取请求
2.  提供清晰的标题和描述
3.  引用相关问题（例如，“关闭 #123”）
4.  解释内容和原因

### 7. 审查过程

- 维护者将审查您的 PR
- 建设性地处理反馈
- 进行请求的更改
- 合并前测试必须通过

## 构建文档

在本地预览文档：

```bash
# 启动本地文档服务器
hatch run mkdocs serve
```

访问 `http://127.0.0.1:8000` 查看您的更改。

## 代码风格指南

### Python 代码

- 行长：最大 150 个字符
- 使用类型提示
- 函数/变量使用 snake_case
- 类使用 PascalCase
- 描述性文档字符串

### 示例：
```python
def get_filing_documents(
    filing: Filing,
    document_type: Optional[str] = None
) -> List[Document]:
    """
    从 SEC 备案中检索文档。
    
    参数：
        filing: 用于提取文档的 Filing 对象
        document_type: 特定文档类型的可选过滤器
        
    返回：
        符合条件的 Document 对象列表
    """
    # 实现
```

### 文档
- 使用清晰、简洁的语言
- 包含代码示例
- 链接到相关主题
- 保持格式一致

## 测试指南

### 编写测试
- 测试文件镜像源结构
- 使用描述性测试名称
- 覆盖边缘情况
- 模拟外部依赖项

### 示例：
```python
def test_company_retrieval_by_ticker():
    """测试可以通过股票代码检索公司。"""
    company = Company("AAPL")
    assert company.name == "Apple Inc."
    assert company.cik == 320193
```

## 获取帮助

- 💬 [GitHub Discussions](https://github.com/dgunning/edgartools/discussions) - 提问
- 📧 [电子邮件](mailto:edgartools@example.com) - 直接联系
- 📚 [文档](https://dgunning.github.io/edgartools/) - 使用指南

## 致谢

贡献者将在以下方面获得认可：
- [GitHub 贡献者](https://github.com/dgunning/edgartools/graphs/contributors)
- 发布说明
- 文档致谢

## 支持项目

如果您觉得 EdgarTools 有价值，请考虑：

<a href="https://www.buymeacoffee.com/edgartools" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="给我买杯咖啡" style="height: 50px !important;width: 180px !important;" >
</a>

您的支持有助于：

- 🚀 维护和改进库
- 📚 保持文档最新
- 🐛 快速修复错误
- ✨ 添加新功能
- 💻 保持项目免费和开源

感谢您为 EdgarTools 做出贡献！🙏
