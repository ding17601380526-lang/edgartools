from edgar import *

from edgar.entity import public_companies

if __name__ == '__main__':
    c: Company = Company("AAPL")  # 创建一个公司对象，使用股票代码"AAPL"
    filings = c.get_filings(form="4")  # 获取公司提交的Form 4文件
    ticker = c.tickers  # 获取公司的股票代码
    print(filings)  # 打印文件
    print(c.data.mailing_address)  # 打印公司的邮寄地址
    print(c)  # 打印公司信息