from rich import print

from edgar import *

# 1. 获取您的第一个文件

filings = get_filings()
print(filings)

## 1b 筛选特定文件
insider_filings = get_filings(form="4")
print(insider_filings)

## 1c 获取特定文件
f = filings[10]

# 2. 获取公司

c = Company("AAPL")
print(c)

## 2b 获取公司的文件
aapl_filings = c.get_filings()
print(aapl_filings)

## 2c 获取公司的内部人文件
insider_filings = c.get_filings(form="4")

## 2d 获取公司的特定文件
f = insider_filings[0]

## 2e 从文件中获取数据
form4 = f.obj()
print(form4)


# 3 获取公司财务数据

tenq_filings = c.get_filings(form="10-Q")
f = tenq_filings.latest()
xb = f.xbrl()

inc = xb.statements.income_statement()
print(inc)
