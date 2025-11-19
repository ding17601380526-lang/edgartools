from edgar.funds import *

def research_investment_fund(ticker):
    """
    研究投资基金表现并与竞争对手进行比较。

    参数:
        ticker: 投资基金的股票代码（例如，'Vanguard' 或 'Fidelity'）
    """
    fund_class:FundClass = get_fund_class("VFIAX")
    fund = fund_class.fund
    fund_class
    print(fund)

if __name__ == '__main__':
    research_investment_fund("VFIAX")