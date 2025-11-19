# edgartools 中的 SSL 验证配置

## 概述
本文档概述了在 edgartools 库中配置 SSL 验证的设计和建议，这对于具有 SSL 检查或类似网络配置的企业环境特别有用。

## 实施

### 1. 环境变量控制
主要方法是使用 `EDGARTOOLS_VERIFY_SSL` 环境变量：

```python
verify = os.environ.get("EDGARTOOLS_VERIFY_SSL", "true").lower() != "false"
```

- 默认：启用 SSL 验证（更安全的默认设置）
- 禁用：设置 `EDGARTOOLS_VERIFY_SSL=false`

### 2. 内部配置
库的 HTTP 客户端层可以配置为在需要时禁用 SSL 验证。这由库内部处理，不需要与 HTTP 客户端直接交互。

## 用法示例

### 使用环境变量
```bash
# 禁用 SSL 验证
export EDGARTOOLS_VERIFY_SSL=false
python your_script.py

# 启用 SSL 验证（默认）
export EDGARTOOLS_VERIFY_SSL=true
python your_script.py
```

### 使用直接配置
```python
from edgar import httpclient

# 禁用特定客户端的 SSL 验证
with httpclient.http_client(verify=False) as client:
    # 发出请求...
    ...
```

## 安全注意事项

1.  **默认安全**：默认情况下启用 SSL 验证以维护安全。
2.  **有针对性的使用**：仅在必要时在受控环境中禁用 SSL 验证（例如，具有 SSL 检查的公司网络）。
3.  **风险意识**：禁用 SSL 验证会使 HTTPS 连接可能不安全。仅在您了解安全隐患时使用。

## 最佳实践

1.  **首选环境变量**：使用环境变量进行全局配置，以避免对安全设置进行硬编码。
2.  **配置范围**：SSL 验证设置全局适用于库发出的所有 HTTP 请求。
3.  **文档**：始终在代码中记录禁用 SSL 验证的时间和原因。
4.  **安全审查**：让您的安全团队审查任何永久性的 SSL 验证禁用。
