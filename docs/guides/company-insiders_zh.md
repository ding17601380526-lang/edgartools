# 获取公司内部人员列表

本指南展示了如何通过编写一个简单的脚本来循环遍历公司的 Form 4 备案并获取**姓名**和**职位**，从而获取公司内部人员列表。


## 1. 确定合适的日期范围

方法是获取过去 6 个月的所有 Form 4 内部人员备案。要指定日期范围，我们使用 `timedelta` 从 `datetime.now()` 中减去 6 个月。

```python
from datetime import datetime, timedelta
from edgar import *

date_range = ((datetime.now() - timedelta(days=6*30)) # 大约 6 个月
              .strftime('%Y-%m-%d:'))  
```

## 2. 获取公司备案
现在我们可以使用 `Company` 类来获取公司过去 6 个月的备案。

```python
c: Company = Company(ticker)
filings: EntityFilings = c.get_filings(form='4', filing_date=date_range)
```

## 3. 从每个 Form 4 中收集数据

现在我们循环遍历每个备案并获取所有权摘要，其中包含内部人员姓名及其职位。
每个 Form4 都有一个 `OwnershipSummary` 对象，我们可以将其转换为 DataFrame。

```python
dfs = [] # 用于保存每个备案的 DataFrame 列表
for filing in tqdm(filings):
    form4: Form4 = filing.obj()
    summary = form4.get_ownership_summary()
    dfs.append(summary.to_dataframe()[['Insider', 'Position']])
```

## 4. 合并 DataFrames

最后，我们可以将所有 DataFrames 连接成一个 DataFrame 并删除重复项，以获取唯一的内部人员列表。

```python
import pandas as pd
insiders = (pd.concat(dfs, ignore_index=True)
                 .drop_duplicates().reset_index(drop=True)
                 .sort_values(by='Position',
                              key=lambda col: col == 'Director', 
                              ascending=True)
            )
```

## 5. 整合所有内容

获取公司内部人员的完整代码如下。请注意，我们将其放在一个函数中，以便我们可以轻松地将其用于不同的股票代码。

```python
import pandas as pd
from rich import print
from tqdm.auto import tqdm

from edgar import *
from edgar.entity import EntityFilings
from edgar.ownership import Form4
from datetime import datetime, timedelta


# 计算从今天起 6 个月前的日期

date_range = ((datetime.now() - timedelta(days=6*30)) # 大约 6 个月
              .strftime('%Y-%m-%d:'))


def get_insiders(ticker):
    c: Company = Company(ticker)
    filings: EntityFilings = c.get_filings(form='4', filing_date=date_range)

    dfs = []

    for filing in tqdm(filings):
        form4: Form4 = filing.obj()
        summary = form4.get_ownership_summary()
        dfs.append(summary.to_dataframe()[['Insider', 'Position']])

    insiders = (pd.concat(dfs, ignore_index=True)
                 .drop_duplicates().reset_index(drop=True)
                 .sort_values(by='Position', key=lambda col: col == 'Director', ascending=True)
                 )
    return insiders

if __name__ == '__main__':
    insiders = get_insiders("NFLX")
    print(insiders)
```
