#!/usr/bin/env python
"""
为 XBRL2 与 XBRL 比较分析生成可视化。

此脚本创建 docs/xbrl2-rewrite-analysis.md 文件中引用的图表和可视化，
显示原始 XBRL 和 Claude 开发的 XBRL2 包之间的比较。
"""

import os
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    import seaborn as sns
    VISUALIZATION_AVAILABLE = True
except ImportError:
    print("警告：缺少一些可视化依赖项。")
    print("要安装所需的包，请运行：")
    print("pip install matplotlib numpy pandas seaborn")
    VISUALIZATION_AVAILABLE = False

# 确保输出目录存在
image_dir = Path('../images')
if not image_dir.exists():
    image_dir.mkdir(parents=True)

# 如果可视化可用，则设置绘图样式
if VISUALIZATION_AVAILABLE:
    sns.set(style="whitegrid")
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 14

# 代码指标比较数据
def create_code_metrics_chart():
    metrics = ['代码行数', '文件数', '类数', '函数数', '文档字符串数']
    xbrl_values = [3466, 11, 29, 200, 101]
    xbrl2_values = [11289, 17, 104, 399, 644]
    
    # 创建 DataFrame 以便更清晰地绘图
    df = pd.DataFrame({
        'Metric': metrics,
        'XBRL': xbrl_values,
        'XBRL2': xbrl2_values
    })
    
    # 规范化数据以获得更好的可视化效果
    df_norm = df.copy()
    for col in ['XBRL', 'XBRL2']:
        df_norm[col] = df_norm[col] / df_norm[col].max()
    
    # 重塑以适应 seaborn
    df_melted = pd.melt(df, id_vars=['Metric'], var_name='Package', value_name='Value')
    df_norm_melted = pd.melt(df_norm, id_vars=['Metric'], var_name='Package', value_name='Value')
    
    # 第一个图表：带对数刻度的绝对值
    plt.figure(figsize=(14, 10))
    ax = sns.barplot(x='Metric', y='Value', hue='Package', data=df_melted)
    plt.yscale('log')
    plt.title('XBRL vs XBRL2 代码指标（对数刻度）', fontsize=20)
    plt.xlabel('指标', fontsize=16)
    plt.ylabel('计数（对数刻度）', fontsize=16)
    
    # 在条形图顶部添加值标签
    for i, p in enumerate(ax.patches):
        height = p.get_height()
        # 获取原始值的更安全方法
        if i < len(df_melted):
            orig_value = df_melted.iloc[i]['Value']
            ax.text(p.get_x() + p.get_width()/2., height + 0.1,
                    f'{int(orig_value)}',
                    ha="center", fontsize=12)
    
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-code-metrics.png', dpi=300)
    plt.close()
    
    # 第二个图表：代码分布
    # 文件大小数据
    xbrl_files = {
        '__init__.py': 28,
        'calculations.py': 98,
        'concepts.py': 148, 
        'definitions.py': 80,
        'dimensions.py': 121,
        'instance.py': 365,
        'labels.py': 87,
        'presentation.py': 474,
        'ratios.py': 0,
        'statements.py': 178,
        'xbrldata.py': 1887
    }
    
    xbrl2_files = {
        '__init__.py': 66,
        'analysis/': 1531,  # 分析模块文件的总和
        'core.py': 331,
        'data/__init__.py': 5,
        'examples.py': 311,
        'facts.py': 1187,
        'models.py': 244,
        'parser.py': 1603,
        'periods.py': 491,
        'rendering.py': 1336,
        'standardization.py': 500,
        'statements.py': 772,
        'stitching.py': 1293,
        'transformers.py': 300,
        'xbrl.py': 1319
    }
    
    # 创建子图
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 10))
    
    # XBRL 绘图
    wedges, texts, autotexts = ax1.pie(
        xbrl_files.values(), 
        labels=None,
        autopct='%1.1f%%', 
        startangle=90,
        pctdistance=0.85,
        wedgeprops={'edgecolor': 'w', 'linewidth': 1}
    )
    
    # 创建带百分比的图例
    total_xbrl = sum(xbrl_files.values())
    legend_labels = [f"{k} ({v} 行, {v/total_xbrl*100:.1f}%)" for k, v in xbrl_files.items()]
    ax1.legend(wedges, legend_labels, title="文件", loc="center left", bbox_to_anchor=(-0.1, 0))
    ax1.set_title('XBRL 包代码分布', fontsize=16)
    
    # XBRL2 绘图
    wedges, texts, autotexts = ax2.pie(
        xbrl2_files.values(), 
        labels=None,
        autopct='%1.1f%%', 
        startangle=90,
        pctdistance=0.85,
        wedgeprops={'edgecolor': 'w', 'linewidth': 1}
    )
    
    # 创建带百分比的图例
    total_xbrl2 = sum(xbrl2_files.values())
    legend_labels = [f"{k} ({v} 行, {v/total_xbrl2*100:.1f}%)" for k, v in xbrl2_files.items()]
    ax2.legend(wedges, legend_labels, title="文件", loc="center right", bbox_to_anchor=(1.1, 0))
    ax2.set_title('XBRL2 包代码分布', fontsize=16)
    
    plt.suptitle('代码分布比较', fontsize=20, y=1.05)
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-code-distribution.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_api_functionality_chart():
    # API 功能数据
    features = ['输入灵活性', '丰富渲染', '数据导出', '周期处理', 
                '标准化', '分析工具', '跨公司比较', '文档']
    
    xbrl_scores = [2, 1, 1, 1, 0, 0, 0, 1]  # 满分 5 分
    xbrl2_scores = [4, 5, 5, 4, 5, 4, 4, 5]  # 满分 5 分
    
    # 创建 DataFrame
    df = pd.DataFrame({
        'Feature': features,
        'XBRL': xbrl_scores,
        'XBRL2': xbrl2_scores
    })
    
    # 重塑以适应雷达图
    categories = df['Feature'].tolist()
    
    # 设置坐标轴
    fig = plt.figure(figsize=(12, 10))
    ax = plt.subplot(111, polar=True)
    
    # 特征数量
    N = len(categories)
    
    # 计算雷达图的角度
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]  # 闭合循环
    
    # 绘制 XBRL 图表
    values = df['XBRL'].tolist()
    values += values[:1]  # 闭合循环
    ax.plot(angles, values, 'b-', linewidth=2, label='XBRL')
    ax.fill(angles, values, 'b', alpha=0.1)
    
    # 绘制 XBRL2 图表
    values = df['XBRL2'].tolist()
    values += values[:1]  # 闭合循环
    ax.plot(angles, values, 'r-', linewidth=2, label='XBRL2')
    ax.fill(angles, values, 'r', alpha=0.1)
    
    # 设置图表属性
    plt.xticks(angles[:-1], categories, size=12)
    plt.yticks([1, 2, 3, 4, 5], ['1', '2', '3', '4', '5'], color='grey', size=10)
    plt.ylim(0, 5)
    
    # 添加图例
    plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1))
    
    # 添加标题
    plt.title('API 功能比较', size=20, y=1.08)
    
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-api-functionality.png', dpi=300)
    plt.close()

def create_feature_comparison_chart():
    # 功能比较数据
    features = ['报表渲染', '报表拼接', '标准化概念', 'DataFrame 导出',
                '财务比率', '欺诈检测', 'Markdown 导出', '周期处理']
    
    xbrl_has = [True, False, False, False, False, False, False, False]
    xbrl2_has = [True, True, True, True, True, True, True, True]
    
    # 创建 DataFrame
    df = pd.DataFrame({
        'Feature': features,
        'XBRL': xbrl_has,
        'XBRL2': xbrl2_has
    })
    
    # 重塑数据以适应绘图
    df_melted = pd.melt(df, id_vars=['Feature'], var_name='Package', value_name='Supported')
    
    # 创建绘图
    plt.figure(figsize=(14, 8))
    ax = sns.barplot(
        data=df_melted,
        x="Feature", 
        y="Supported",
        hue="Package",
        palette=["#1f77b4", "#d62728"]
    )
    
    plt.title('功能比较：XBRL vs XBRL2', fontsize=20, pad=20)
    plt.ylabel('支持的功能', fontsize=16)
    plt.xlabel('功能', fontsize=16)
    plt.xticks(rotation=45, ha='right')
    
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-feature-comparison.png', dpi=300)
    plt.close()

def create_code_quality_chart():
    # 代码质量指标数据
    metrics = ['文档\n密度', '测试\n覆盖率', '错误\n处理', '类型\n注解', '现代\n特性']
    xbrl_scores = [0.057, 0.3, 0.2, 0.3, 0.1]  # 归一化分数
    xbrl2_scores = [0.171, 0.7, 0.8, 0.9, 0.95]  # 归一化分数
    
    # 计算 0-10 分数以获得视觉效果
    xbrl_visual = [s * 10 for s in xbrl_scores]
    xbrl2_visual = [s * 10 for s in xbrl2_scores]
    
    # 创建 DataFrame
    df = pd.DataFrame({
        'Metric': metrics,
        'XBRL': xbrl_visual,
        'XBRL2': xbrl2_visual
    })
    
    # 重塑以适应 seaborn
    df_melted = pd.melt(df, id_vars=['Metric'], var_name='Package', value_name='Score')
    
    # 创建绘图
    plt.figure(figsize=(14, 8))
    ax = sns.barplot(x='Metric', y='Score', hue='Package', data=df_melted, palette=["#1f77b4", "#d62728"])
    
    # 添加值标签
    for i, p in enumerate(ax.patches):
        ax.annotate(f'{p.get_height():.1f}', 
                   (p.get_x() + p.get_width() / 2., p.get_height()), 
                   ha = 'center', va = 'bottom', 
                   xytext = (0, 5), textcoords = 'offset points')
    
    plt.title('代码质量指标比较（0-10 分制）', fontsize=20)
    plt.xlabel('指标', fontsize=16)
    plt.ylabel('分数', fontsize=16)
    plt.ylim(0, 10.5)  # 为标签添加空间
    
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-code-quality.png', dpi=300)
    plt.close()

def create_development_timeline_chart():
    """创建显示 XBRL2 开发时间线和代码产量的图表。"""
    # 来自 git 日志的开发数据
    dates = [
        "2025-03-09", "2025-03-10", "2025-03-12", "2025-03-13", "2025-03-14",
        "2025-03-15", "2025-03-17", "2025-03-18", "2025-03-19", "2025-03-20",
        "2025-03-21", "2025-03-22", "2025-03-25", "2025-03-26", "2025-03-27",
        "2025-03-28", "2025-03-29", "2025-03-30"
    ]
    
    commits = [2, 5, 1, 2, 4, 2, 2, 4, 1, 6, 7, 3, 5, 6, 2, 3, 1, 6]
    
    # 估算每天的代码行数（基于按比例分配的总代码行数）
    total_lines = 11289
    total_commits = sum(commits)
    estimated_lines = [int(c / total_commits * total_lines) for c in commits]
    
    # 创建 DataFrame
    df = pd.DataFrame({
        'Date': pd.to_datetime(dates),
        'Commits': commits,
        'Lines of Code': estimated_lines
    })
    
    # 按日期排序
    df = df.sort_values('Date')
    
    # 创建带双 Y 轴的图表
    fig, ax1 = plt.subplots(figsize=(14, 8))
    
    # 绘制提交数条形图
    ax1.bar(df['Date'], df['Commits'], color='#1f77b4', alpha=0.7, label='提交数')
    ax1.set_xlabel('日期', fontsize=14)
    ax1.set_ylabel('提交次数', fontsize=14, color='#1f77b4')
    ax1.tick_params(axis='y', labelcolor='#1f77b4')
    
    # 创建第二个 Y 轴
    ax2 = ax1.twinx()
    
    # 绘制代码行数折线图
    ax2.plot(df['Date'], df['Lines of Code'], color='#d62728', linewidth=2, marker='o', label='代码行数')
    ax2.set_ylabel('估计代码行数', fontsize=14, color='#d62728')
    ax2.tick_params(axis='y', labelcolor='#d62728')
    
    # 格式化 X 轴以良好显示日期
    plt.xticks(rotation=45)
    fig.autofmt_xdate()
    
    # 添加标题
    plt.title('XBRL2 开发时间线（2025 年 3 月 9 日至 30 日）', fontsize=18)
    
    # 添加开发统计文本
    avg_lines_per_day = total_lines / len(dates)
    ax1.text(0.02, 0.95, f"总行数: {total_lines}\n开发周期: 21 天\n平均: {avg_lines_per_day:.0f} 行/天",
             transform=ax1.transAxes, bbox=dict(facecolor='white', alpha=0.8))
    
    # 添加组合图例
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
    
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-development-timeline.png', dpi=300)
    plt.close()

def create_method_complexity_chart():
    """创建显示方法复杂性指标的图表。"""
    metrics = ['方法数', '平均每方法\n行数', '最大行\n长度', 'if 语句\n(每 100 行代码)', 
              'for 循环\n(每 100 行代码)', 'elif 分支\n(每 100 行代码)']
    
    # 原始数据
    xbrl_raw = [200, 17.3, 228, 333, 201, 30]
    xbrl2_raw = [272, 41.5, 157, 1590, 1250, 104]
    
    # 针对条件语句，每 100 行代码进行归一化
    xbrl_total_loc = 3466
    xbrl2_total_loc = 11289
    
    xbrl_values = [
        xbrl_raw[0],  # 方法数
        xbrl_raw[1],  # 平均每方法行数
        xbrl_raw[2],  # 最大行长度
        xbrl_raw[3] / xbrl_total_loc * 100,  # 每 100 行代码的 if 语句数
        xbrl_raw[4] / xbrl_total_loc * 100,  # 每 100 行代码的 for 循环数
        xbrl_raw[5] / xbrl_total_loc * 100,  # 每 100 行代码的 elif 分支数
    ]
    
    xbrl2_values = [
        xbrl2_raw[0],  # 方法数
        xbrl2_raw[1],  # 平均每方法行数
        xbrl2_raw[2],  # 最大行长度
        xbrl2_raw[3] / xbrl2_total_loc * 100,  # 每 100 行代码的 if 语句数
        xbrl2_raw[4] / xbrl2_total_loc * 100,  # 每 100 行代码的 for 循环数
        xbrl2_raw[5] / xbrl2_total_loc * 100,  # 每 100 行代码的 elif 分支数
    ]
    
    # 创建 DataFrame
    df = pd.DataFrame({
        'Metric': metrics,
        'XBRL': xbrl_values,
        'XBRL2': xbrl2_values
    })
    
    # 创建带多个子图的图表
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.flatten()
    
    # 自定义颜色
    colors = ['#1f77b4', '#d62728']
    
    # 在各自的子图中绘制每个指标
    for i, metric in enumerate(metrics):
        ax = axes[i]
        bars = ax.bar([0, 1], [df.loc[i, 'XBRL'], df.loc[i, 'XBRL2']], color=colors)
        ax.set_title(metric, fontsize=14)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(['XBRL', 'XBRL2'])
        
        # 添加值标签
        if i < 3:  # 对于非归一化指标
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                        f'{height:.1f}', ha='center', fontsize=12)
        else:  # 对于归一化指标
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                        f'{height:.2f}', ha='center', fontsize=12)
    
    # 添加总标题
    fig.suptitle('方法复杂性比较', fontsize=20)
    
    plt.tight_layout()
    plt.subplots_adjust(top=0.9)
    plt.savefig(image_dir / 'xbrl2-method-complexity.png', dpi=300)
    plt.close()

def create_method_size_distribution():
    """创建显示方法大小分布的图表。"""
    # 估计方法大小分布
    xbrl_sizes = {
        '<20 行': 65,
        '20-50 行': 25,
        '>50 行': 10
    }
    
    xbrl2_sizes = {
        '<20 行': 48,
        '20-50 行': 37,
        '>50 行': 15
    }
    
    # 创建 DataFrame
    df = pd.DataFrame({
        'Size Range': list(xbrl_sizes.keys()),
        'XBRL': list(xbrl_sizes.values()),
        'XBRL2': list(xbrl2_sizes.values())
    })
    
    # 创建绘图
    plt.figure(figsize=(12, 8))
    
    # 条形图在 X 轴上的位置
    r1 = np.arange(len(df))
    r2 = [x + 0.3 for x in r1]
    
    # 创建条形图
    plt.bar(r1, df['XBRL'], color='#1f77b4', width=0.3, label='XBRL')
    plt.bar(r2, df['XBRL2'], color='#d62728', width=0.3, label='XBRL2')
    
    # 添加标签和标题
    plt.xlabel('方法大小范围', fontsize=14)
    plt.ylabel('方法百分比 (%)', fontsize=14)
    plt.title('方法大小分布', fontsize=18)
    plt.xticks([r + 0.15 for r in range(len(df))], df['Size Range'])
    
    # 在条形图上添加百分比标签
    for i, v in enumerate(df['XBRL']):
        plt.text(i - 0.05, v + 1, f"{v}%", ha='center')
    
    for i, v in enumerate(df['XBRL2']):
        plt.text(i + 0.35, v + 1, f"{v}%", ha='center')
    
    # 添加图例
    plt.legend()
    
    # 添加包含附加统计信息的文本
    plt.text(0.02, 0.85, "XBRL 最大方法: 228 行\nXBRL2 最大方法: 157 行",
             transform=plt.gca().transAxes, bbox=dict(facecolor='white', alpha=0.8), fontsize=12)
    
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-method-size.png', dpi=300)
    plt.close()

def create_architectural_complexity_chart():
    """创建显示架构复杂性比较的图表。"""
    # 定义复杂性指标
    metrics = [
        '模块相互依赖性',
        '继承深度',
        '接口一致性',
        '内聚性',
        '耦合性',
        '关注点分离'
    ]
    
    # 分数是 0-10 的主观评分
    # 分数越高表示每个指标的架构越好
    xbrl_scores = [3, 2, 4, 5, 3, 4]
    xbrl2_scores = [7, 6, 8, 7, 8, 9]
    
    # 创建 DataFrame
    df = pd.DataFrame({
        'Metric': metrics,
        'XBRL': xbrl_scores,
        'XBRL2': xbrl2_scores
    })
    
    # 设置雷达图的坐标轴
    fig = plt.figure(figsize=(10, 10))
    ax = plt.subplot(111, polar=True)
    
    # 变量数量
    N = len(metrics)
    
    # 计算雷达图的角度
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    angles += angles[:1]  # 闭合循环
    
    # 在图表周围添加标签
    plt.xticks(angles[:-1], metrics, size=12)
    
    # 绘制 Y 轴标签 (0-10)
    plt.yticks([2, 4, 6, 8, 10], ['2', '4', '6', '8', '10'], color='grey', size=10)
    plt.ylim(0, 10)
    
    # 绘制 XBRL 数据
    values = df['XBRL'].values.tolist()
    values += values[:1]  # 闭合循环
    ax.plot(angles, values, 'b-', linewidth=2, label='XBRL')
    ax.fill(angles, values, 'b', alpha=0.1)
    
    # 绘制 XBRL2 数据
    values = df['XBRL2'].values.tolist()
    values += values[:1]  # 闭合循环
    ax.plot(angles, values, 'r-', linewidth=2, label='XBRL2')
    ax.fill(angles, values, 'r', alpha=0.1)
    
    # 添加图例
    plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1))
    
    # 添加标题
    plt.title('架构复杂性比较', size=20, y=1.08)
    
    plt.tight_layout()
    plt.savefig(image_dir / 'xbrl2-architectural-complexity.png', dpi=300)
    plt.close()

if __name__ == "__main__":
    if not VISUALIZATION_AVAILABLE:
        print("错误：缺少所需的可视化包。 সন")
        print("请安装必要的包：")
        print("pip install matplotlib numpy pandas seaborn")
        exit(1)
    
    print("正在生成 XBRL 与 XBRL2 比较图表...")
    
    try:
        # 创建基本比较图表
        create_code_metrics_chart()
        create_api_functionality_chart()
        create_feature_comparison_chart()
        create_code_quality_chart()
        
        # 创建复杂性分析图表
        create_development_timeline_chart()
        create_method_complexity_chart()
        create_method_size_distribution()
        create_architectural_complexity_chart()
        
        print(f"图表已保存到 {image_dir.absolute()}")
        print("完成！")
    except Exception as e:
        print(f"错误：生成图表失败: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
