from edgar import *
from edgar.xbrl import *
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.ticker as mtick

def plot_revenue_simple(ticker:str):
    """创建一个简单的财务图表，显示收入、毛利润和净收入。
    
    此简化版本非常适合 README 示例和快速可视化。
    
    参数:
        ticker: 公司的股票代码（例如，微软的 'MSFT'）
    
    返回:
        matplotlib.figure.Figure: 包含财务可视化的图表
    """
    # 获取公司数据
    c = Company(ticker)
    filings = c.get_filings(form="10-K").latest(5)
    xbs = XBRLS.from_filings(filings)
    income_statement = xbs.statements.income_statement()
    income_df = income_statement.to_dataframe()
    
    # 提取财务指标
    net_income = income_df[income_df.concept == "us-gaap_NetIncomeLoss"][income_statement.periods].iloc[0]
    gross_profit = income_df[income_df.concept == "us-gaap_GrossProfit"][income_statement.periods].iloc[0]
    revenue = income_df[income_df.label == "Revenue"][income_statement.periods].iloc[0]
    
    # 将周期转换为财政年度以提高可读性
    periods = [pd.to_datetime(period).strftime('FY%y') for period in income_statement.periods]
    
    # 反转顺序，使最近的年份在最后（从最旧到最新）
    periods = periods[::-1]
    revenue_values = revenue.values[::-1]
    gross_profit_values = gross_profit.values[::-1]
    net_income_values = net_income.values[::-1]
    
    # 创建用于绘图的 DataFrame
    plot_data = pd.DataFrame({
        'Revenue': revenue_values,
        'Gross Profit': gross_profit_values,
        'Net Income': net_income_values
    }, index=periods)
    
    # 转换为十亿以提高可读性
    plot_data = plot_data / 1e9
    
    # 创建图表
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # 将数据绘制为带标记的线条
    plot_data.plot(kind='line', marker='o', ax=ax, linewidth=2.5)
    
    # 格式化 Y 轴以显示十亿，带 1 位小数
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:.1f}B'))
    
    # 添加标签和标题
    ax.set_xlabel('财政年度')
    ax.set_ylabel('十亿美元')
    ax.set_title(f'{c.name} ({ticker}) 财务表现')
    
    # 添加网格以提高可读性
    ax.grid(True, linestyle='--', alpha=0.7)
    
    # 添加来源说明
    plt.figtext(0.5, 0.01, '来源: SEC EDGAR via edgartools', ha='center', fontsize=9)
    
    # 改进布局
    plt.tight_layout(rect=[0, 0.03, 1, 0.97])
    
    return fig


def plot_revenue_complex(ticker:str):
    """创建一个综合财务图表，显示收入、毛利润和净收入，并带有详细注释。
    
    此版本包括利润率、增长率和详细格式。
    
    参数:
        ticker: 公司的股票代码（例如，微软的 'MSFT'）
    
    返回:
        matplotlib.figure.Figure: 包含财务可视化的图表
    """
    # 获取公司数据
    c = Company(ticker)
    filings = c.get_filings(form="10-K").latest(5)
    xbs = XBRLS.from_filings(filings)
    income_statement = xbs.statements.income_statement()
    income_df = income_statement.to_dataframe()
    
    # 提取财务指标
    net_income = income_df[income_df.concept == "us-gaap_NetIncomeLoss"][income_statement.periods].iloc[0]
    gross_profit = income_df[income_df.concept == "us-gaap_GrossProfit"][income_statement.periods].iloc[0]
    revenue = income_df[income_df.label == "Revenue"][income_statement.periods].iloc[0]
    
    # 将周期转换为财政年度以提高可读性
    periods = [pd.to_datetime(period).strftime('FY%y') for period in income_statement.periods]
    
    # 反转顺序，使最近的年份在最后
    periods = periods[::-1]
    revenue_values = revenue.values[::-1]
    gross_profit_values = gross_profit.values[::-1]
    net_income_values = net_income.values[::-1]
    
    # 创建用于绘图的 DataFrame
    plot_data = pd.DataFrame({
        'Revenue': revenue_values,
        'Gross Profit': gross_profit_values,
        'Net Income': net_income_values
    }, index=periods)
    
    # 转换为十亿以提高可读性
    plot_data = plot_data / 1e9
    
    # 计算利润率用于次坐标轴
    margins = pd.DataFrame({
        'Gross Margin': plot_data['Gross Profit'] / plot_data['Revenue'] * 100,
        'Net Margin': plot_data['Net Income'] / plot_data['Revenue'] * 100
    }, index=periods)
    
    # 创建图表和主坐标轴
    fig, ax1 = plt.subplots(figsize=(12, 8))
    
    # 将财务指标绘制为条形图
    x = np.arange(len(periods))
    width = 0.25
    
    ax1.bar(x - width, plot_data['Revenue'], width, label='收入', color='#3498db', alpha=0.8)
    ax1.bar(x, plot_data['Gross Profit'], width, label='毛利润', color='#2ecc71', alpha=0.8)
    ax1.bar(x + width, plot_data['Net Income'], width, label='净收入', color='#9b59b6', alpha=0.8)
    
    # 创建利润率的次坐标轴
    ax2 = ax1.twinx()
    ax2.plot(x, margins['Gross Margin'], 'o-', color='#2ecc71', linewidth=2, label='毛利率 %')
    ax2.plot(x, margins['Net Margin'], 's-', color='#9b59b6', linewidth=2, label='净利率 %')
    
    # 设置坐标轴标签和格式
    ax1.set_xlabel('财政年度', fontsize=12, fontweight='bold')
    ax1.set_ylabel('十亿美元', fontsize=12, fontweight='bold')
    ax2.set_ylabel('利润率 (%)', fontsize=12, fontweight='bold')
    
    # 格式化 Y 轴以显示十亿，带 1 位小数
    ax1.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'${x:.1f}B'))
    ax2.yaxis.set_major_formatter(mtick.PercentFormatter())
    
    # 设置 X 轴刻度位置和标签
    ax1.set_xticks(x)
    ax1.set_xticklabels(periods)
    
    # 添加标题和副标题
    plt.title(f'{c.name} ({ticker}) 财务表现', fontsize=16, fontweight='bold', pad=20)
    plt.figtext(0.5, 0.01, '来源: SEC EDGAR via edgartools', ha='center', fontsize=10)
    
    # 添加网格以提高可读性
    ax1.grid(axis='y', linestyle='--', alpha=0.7)
    
    # 合并两个坐标轴的图例
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', frameon=True, fontsize=10)
    
    # 在条形图顶部添加值注释
    for i, metric in enumerate(['Revenue', 'Gross Profit', 'Net Income']):
        for j, value in enumerate(plot_data[metric]):
            offset = (i - 1) * width
            ax1.annotate(f'${value:.1f}B', 
                        xy=(j + offset, value), 
                        xytext=(0, 3),
                        textcoords='offset points',
                        ha='center', va='bottom',
                        fontsize=8, fontweight='bold')
    
    # 添加年份之间的增长率
    for metric in ['Revenue', 'Gross Profit', 'Net Income']:
        for i in range(1, len(periods)):
            growth = ((plot_data[metric].iloc[i] / plot_data[metric].iloc[i-1]) - 1) * 100
            offset = (list(plot_data.columns).index(metric) - 1) * width
            ax1.annotate(f'{growth:+.1f}%', 
                        xy=(i + offset, plot_data[metric].iloc[i]), 
                        xytext=(0, -15),
                        textcoords='offset points',
                        ha='center', 
                        color='#e74c3c' if growth < 0 else '#27ae60',
                        fontsize=8, fontweight='bold')
    
    plt.tight_layout(rect=[0, 0.03, 1, 0.97])
    return fig


# 为了向后兼容
def plot_revenue(ticker:str):
    """调用 plot_revenue_complex 的包装函数，用于向后兼容。"""
    return plot_revenue_complex(ticker)

if __name__ == '__main__':
    # 创建简单和复杂的两种可视化
    fig_simple = plot_revenue_simple("MSFT")
    plt.figure(fig_simple.number)
    plt.show()
    
    fig_complex = plot_revenue_complex("MSFT")
    plt.figure(fig_complex.number)
    plt.show()
    
    # 取消注释以保存图表
    fig_simple.savefig("MSFT_financial_simple.png", dpi=300, bbox_inches='tight')
    fig_complex.savefig("MSFT_financial_complex.png", dpi=300, bbox_inches='tight')