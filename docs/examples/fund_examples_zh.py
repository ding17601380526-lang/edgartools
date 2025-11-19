"""
演示新基金实体 API 的示例脚本。

此脚本展示了如何使用新的基金实体 API 来处理基金实体：
- FundCompany：代表法律实体（例如，“Vanguard”）
- FundSeries：代表特定的基金产品（例如，“Vanguard 500 指数基金”）
- FundClass：代表特定的份额类别（例如，“Vanguard 500 指数海军上将份额”）

新的 API 提供：
1. 一个智能查找函数 (find_fund)，返回适当的实体类型
2. 每个实体类型的专用获取函数
3. 相关实体之间的导航
"""
from edgar.funds import (
    find_fund,
    get_fund_company,
    get_fund_series,
    get_fund_class,
)


def demonstrate_find_fund():
    """演示智能查找函数。"""
    print("\n=== 智能查找示例 ===")
    
    # 通过 CIK 查找基金公司
    vanguard = find_fund("0000102909")
    print(f"通过 CIK 0000102909: {vanguard}")
    
    # 通过系列 ID 查找基金系列
    s500_series = find_fund("S000584")
    print(f"通过系列 ID S000584: {s500_series}")
    
    # 通过类别 ID 查找基金类别
    admiral_class = find_fund("C000065928")
    print(f"通过类别 ID C000065928: {admiral_class}")
    
    # 通过股票代码查找基金类别
    investor_class = find_fund("VFINX")
    print(f"通过股票代码 VFINX: {investor_class}")


def demonstrate_specialized_getters():
    """演示专用获取函数。"""
    print("\n=== 专用获取函数示例 ===")
    
    # 直接获取基金公司
    vanguard = get_fund_company("0000102909")
    print(f"基金公司: {vanguard}")
    
    # 直接获取基金系列
    s500_series = get_fund_series("S000584")
    print(f"基金系列: {s500_series}")
    
    # 通过类别 ID 获取基金类别
    admiral_class = get_fund_class("C000065928")
    print(f"通过 ID 获取基金类别: {admiral_class}")
    
    # 通过股票代码获取基金类别
    investor_class = get_fund_class("VFINX")
    print(f"通过股票代码获取基金类别: {investor_class}")

def demonstrate_entity_navigation():
    """演示相关实体之间的导航。"""
    print("\n=== 实体导航示例 ===")

    # 从基金类别开始
    vfinx = get_fund_class("VFINX")
    print(f"从基金类别开始: {vfinx}")

    # 导航到父基金系列
    series = vfinx.series
    print(f"父基金系列: {series}")
    
    # 导航到父基金公司
    company = vfinx.series.fund_company
    print(f"父基金公司: {company}")
    
    # 获取此系列中的所有类别
    classes = series.get_classes()
    print(f"此系列中的所有类别: {[cls.ticker for cls in classes if cls.ticker]}")
    
    # 获取此公司提供的所有系列
    all_series = company.list_series()
    print(f"此公司提供的系列数量: {len(all_series)}")
    print(f"前几个系列: {[s.name for s in all_series[:3]]}")


if __name__ == "__main__":
    try:
        demonstrate_find_fund()
        demonstrate_specialized_getters()
        demonstrate_entity_navigation()
    except Exception as e:
        print(f"错误: {e}")
