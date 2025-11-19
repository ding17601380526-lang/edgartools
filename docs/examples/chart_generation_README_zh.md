# XBRL 与 XBRL2 图表生成

此目录包含用于分析 XBRL2 重写与原始 XBRL 包的脚本和文档。

## 文档

- `docs/xbrl2-rewrite-analysis.md`：比较 XBRL 与 XBRL2 功能和结构的主要分析
- `docs/xbrl2-complexity-analysis.md`：专注于复杂性、方法大小和开发速度的分析

## 图表生成脚本

`generate_xbrl2_charts.py` 脚本为两个 markdown 文件创建可视化。

### 安装要求

要生成图表，您需要以下 Python 包：

```bash
pip install matplotlib numpy pandas seaborn
```

### 用法

从项目根目录运行脚本：

```bash
python generate_xbrl2_charts.py
```

这将在 `docs/images/` 目录中生成以下图表：

1.  **基本比较图表：**
    - `xbrl2-code-metrics.png` - 代码大小和结构指标
    - `xbrl2-code-distribution.png` - 代码在文件中的分布
    - `xbrl2-api-functionality.png` - API 功能比较
    - `xbrl2-feature-comparison.png` - 功能可用性比较
    - `xbrl2-code-quality.png` - 代码质量指标

2.  **复杂性分析图表：**
    - `xbrl2-development-timeline.png` - 随时间变化的开发速度
    - `xbrl2-method-complexity.png` - 方法级复杂性指标
    - `xbrl2-method-size.png` - 方法大小分布
    - `xbrl2-architectural-complexity.png` - 架构设计模式

### 手动创建图表

如果您无法运行脚本，可以手动为 markdown 文件创建可视化：

1.  使用任何可视化工具（Excel、Google 表格等）使用数据创建图表
2.  将图表以 PNG 格式保存在 `docs/images/` 中，名称如上所示
3.  markdown 文件将自动显示这些图表

## 数据来源

此分析中的统计数据和指标来源于：

- Git 日志用于提交统计
- `wc -l` 命令的行数
- 使用 `grep` 和其他 Unix 工具进行代码分析
- 手动代码分析以获取架构和设计模式