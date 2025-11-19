# 多年财务数据 API 指南

了解如何访问多年的财务报表，并通过 FastAPI 端点为 Web 应用程序和数据分析提供服务。

## 概述

本指南演示了如何检索多年的历史财务数据（损益表、资产负债表和现金流量表），并通过专业的 FastAPI 端点公开它。非常适合构建财务仪表板、分析工具或数据 API。

## 快速入门

```python
from edgar import Company
from fastapi import FastAPI, HTTPException
from typing import List, Dict, Any
import pandas as pd

app = FastAPI(title="财务数据 API")

# 获取多年财务数据
company = Company('AAPL')

# 损益表 - 5 年的年度数据
income_stmt = company.income_statement(periods=5, annual=True)

# 资产负债表 - 5 年的年度数据
balance_sheet = company.balance_sheet(periods=5, annual=True)

# 现金流量表 - 5 年的年度数据
cash_flow = company.cash_flow(periods=5, annual=True)

print(f"检索到 {len(income_stmt.periods)} 个期间的数据")
```

## 核心数据检索模式

### 多年年度报表

```python
def get_multi_year_financials(ticker: str, years: int = 5):
    """获取多年的财务报表"""
    company = Company(ticker)
    
    if not company.facts:
        return None
    
    # 获取指定年份的年度数据
    financial_data = {
        'company': {
            'name': company.name,
            'ticker': ticker,
            'shares_outstanding': company.shares_outstanding,
            'public_float': company.public_float
        },
        'income_statement': company.income_statement(periods=years, annual=True),
        'balance_sheet': company.balance_sheet(periods=years, annual=True),
        'cash_flow': company.cash_flow(periods=years, annual=True)
    }
    
    return financial_data

# 示例用法
aapl_data = get_multi_year_financials('AAPL', 7)
print(f"检索到的数据期间：{aapl_data['income_statement'].periods}")
```

### 混合期间分析

```python
def get_comprehensive_data(ticker: str):
    """获取年度和季度数据以进行趋势分析"""
    company = Company(ticker)
    
    if not company.facts:
        return None
    
    return {
        'annual': {
            'income': company.income_statement(periods=5, annual=True),
            'balance': company.balance_sheet(periods=5, annual=True),
            'cashflow': company.cash_flow(periods=5, annual=True)
        },
        'quarterly': {
            'income': company.income_statement(periods=12, annual=False),
            'balance': company.balance_sheet(periods=12, annual=False), 
            'cashflow': company.cash_flow(periods=12, annual=False)
        }
    }

# 获取综合视图
comprehensive = get_comprehensive_data('MSFT')
```

## FastAPI 端点实现

### 基本财务数据端点

```python
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from edgar import Company
import json

app = FastAPI(
    title="财务数据 API",
    description="从 SEC 数据访问多年财务报表",
    version="1.0.0"
)

class FinancialResponse(BaseModel):
    company_info: Dict[str, Any]
    periods: List[str]
    data: Dict[str, Any]
    metadata: Dict[str, Any]

@app.get("/financial/{ticker}/income", response_model=FinancialResponse)
async def get_income_statement(
    ticker: str,
    periods: int = Query(4, description="期间数", ge=1, le=20),
    annual: bool = Query(True, description="年度 (True) 或季度 (False)"),
    concise_format: bool = Query(False, description="使用简洁格式 ($1.0B vs $1,000,000,000)")
):
    """获取多个期间的损益表数据"""
    try:
        company = Company(ticker.upper())
        
        if not company.facts:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的财务数据")
        
        # 获取损益表
        stmt = company.income_statement(periods=periods, annual=annual, concise_format=concise_format)
        
        if not stmt:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的损益表数据")
        
        # 转换为 API 响应格式
        response_data = {
            'company_info': {
                'name': company.name,
                'ticker': ticker.upper(),
                'shares_outstanding': company.shares_outstanding,
                'public_float': company.public_float
            },
            'periods': stmt.periods,
            'data': _convert_statement_to_dict(stmt),
            'metadata': {
                'period_type': 'annual' if annual else 'quarterly',
                'concise_format': concise_format,
                'total_items': len(list(stmt.iter_with_values()))
            }
        }
        
        return FinancialResponse(**response_data)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/financial/{ticker}/balance", response_model=FinancialResponse)  
async def get_balance_sheet(
    ticker: str,
    periods: int = Query(4, description="期间数", ge=1, le=20),
    annual: bool = Query(True, description="年度 (True) 或季度 (False)"),
    concise_format: bool = Query(False, description="使用简洁格式")
):
    """获取多个期间的资产负债表数据"""
    try:
        company = Company(ticker.upper())
        
        if not company.facts:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的财务数据")
        
        stmt = company.balance_sheet(periods=periods, annual=annual, concise_format=concise_format)
        
        if not stmt:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的资产负债表数据")
        
        response_data = {
            'company_info': {
                'name': company.name,
                'ticker': ticker.upper(),
                'shares_outstanding': company.shares_outstanding,
                'public_float': company.public_float
            },
            'periods': stmt.periods,
            'data': _convert_statement_to_dict(stmt),
            'metadata': {
                'period_type': 'annual' if annual else 'quarterly',
                'concise_format': concise_format,
                'total_items': len(list(stmt.iter_with_values()))
            }
        }
        
        return FinancialResponse(**response_data)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/financial/{ticker}/cashflow", response_model=FinancialResponse)
async def get_cash_flow(
    ticker: str,
    periods: int = Query(4, description="期间数", ge=1, le=20),
    annual: bool = Query(True, description="年度 (True) 或季度 (False)"),
    concise_format: bool = Query(False, description="使用简洁格式")
):
    """获取多个期间的现金流量表数据"""
    try:
        company = Company(ticker.upper())
        
        if not company.facts:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的财务数据")
        
        stmt = company.cash_flow(periods=periods, annual=annual, concise_format=concise_format)
        
        if not stmt:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的现金流量表数据")
        
        response_data = {
            'company_info': {
                'name': company.name,
                'ticker': ticker.upper(),
                'shares_outstanding': company.shares_outstanding,
                'public_float': company.public_float
            },
            'periods': stmt.periods,
            'data': _convert_statement_to_dict(stmt),
            'metadata': {
                'period_type': 'annual' if annual else 'quarterly',
                'concise_format': concise_format,
                'total_items': len(list(stmt.iter_with_values()))
            }
        }
        
        return FinancialResponse(**response_data)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def _convert_statement_to_dict(stmt):
    """将报表转换为 API 友好的字典格式"""
    data = {}
    
    for item in stmt.iter_with_values():
        # 创建包含所有期间的项目数据
        item_data = {
            'label': item.label,
            'concept': item.concept,
            'values': {},
            'is_total': getattr(item, 'is_total', False),
            'depth': getattr(item, 'depth', 0)
        }
        
        # 添加每个期间的值
        for period in stmt.periods:
            value = item.values.get(period)
            if value is not None:
                item_data['values'][period] = {
                    'raw_value': value,
                    'display_value': item.get_display_value(period)
                }
        
        data[item.concept] = item_data
    
    return data
```

### 综合多报表端点

```python
class ComprehensiveFinancialResponse(BaseModel):
    company_info: Dict[str, Any]
    periods: List[str]
    income_statement: Dict[str, Any]
    balance_sheet: Dict[str, Any]
    cash_flow: Dict[str, Any]
    key_metrics: Dict[str, Any]
    metadata: Dict[str, Any]

@app.get("/financial/{ticker}/comprehensive", response_model=ComprehensiveFinancialResponse)
async def get_comprehensive_financials(
    ticker: str,
    periods: int = Query(5, description="期间数", ge=1, le=10),
    annual: bool = Query(True, description="年度 (True) 或季度 (False)"),
    concise_format: bool = Query(False, description="使用简洁格式"),
    include_ratios: bool = Query(True, description="计算财务比率")
):
    """获取包括所有报表和关键指标的综合财务数据"""
    try:
        company = Company(ticker.upper())
        
        if not company.facts:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的财务数据")
        
        # 获取所有三个报表
        income_stmt = company.income_statement(periods=periods, annual=annual, concise_format=concise_format)
        balance_sheet = company.balance_sheet(periods=periods, annual=annual, concise_format=concise_format)
        cash_flow = company.cash_flow(periods=periods, annual=annual, concise_format=concise_format)
        
        # 从第一个可用报表中获取期间
        available_periods = []
        if income_stmt:
            available_periods = income_stmt.periods
        elif balance_sheet:
            available_periods = balance_sheet.periods
        elif cash_flow:
            available_periods = cash_flow.periods
        
        if not available_periods:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的财务报表数据")
        
        # 如果请求，则计算关键指标
        key_metrics = {}
        if include_ratios and income_stmt and balance_sheet:
            key_metrics = _calculate_financial_ratios(income_stmt, balance_sheet, cash_flow)
        
        response_data = {
            'company_info': {
                'name': company.name,
                'ticker': ticker.upper(),
                'shares_outstanding': company.shares_outstanding,
                'public_float': company.public_float
            },
            'periods': available_periods,
            'income_statement': _convert_statement_to_dict(income_stmt) if income_stmt else {},
            'balance_sheet': _convert_statement_to_dict(balance_sheet) if balance_sheet else {},
            'cash_flow': _convert_statement_to_dict(cash_flow) if cash_flow else {},
            'key_metrics': key_metrics,
            'metadata': {
                'period_type': 'annual' if annual else 'quarterly',
                'concise_format': concise_format,
                'statements_available': {
                    'income_statement': income_stmt is not None,
                    'balance_sheet': balance_sheet is not None,
                    'cash_flow': cash_flow is not None
                }
            }
        }
        
        return ComprehensiveFinancialResponse(**response_data)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def _calculate_financial_ratios(income_stmt, balance_sheet, cash_flow):
    """从报表中计算关键财务比率"""
    ratios = {}
    
    try:
        # 获取最新期间
        if not income_stmt.periods:
            return ratios
            
        latest_period = income_stmt.periods[0]
        
        # 查找关键项目
        revenue_item = income_stmt.find_item('Revenue')
        net_income_item = income_stmt.find_item('Net Income')
        total_assets_item = balance_sheet.find_item('Assets') if balance_sheet else None
        total_equity_item = balance_sheet.find_item('Equity') if balance_sheet else None
        
        # 计算最新期间的比率
        if revenue_item and net_income_item:
            revenue = revenue_item.values.get(latest_period)
            net_income = net_income_item.values.get(latest_period)
            
            if revenue and net_income and revenue != 0:
                ratios[f'profit_margin_{latest_period.lower().replace(" ", "_")}'] = net_income / revenue
        
        if net_income_item and total_assets_item:
            net_income = net_income_item.values.get(latest_period)
            total_assets = total_assets_item.values.get(latest_period)
            
            if net_income and total_assets and total_assets != 0:
                ratios[f'roa_{latest_period.lower().replace(" ", "_")}'] = net_income / total_assets
        
        if net_income_item and total_equity_item:
            net_income = net_income_item.values.get(latest_period)
            total_equity = total_equity_item.values.get(latest_period)
            
            if net_income and total_equity and total_equity != 0:
                ratios[f'roe_{latest_period.lower().replace(" ", "_")}'] = net_income / total_equity
        
    except Exception as e:
        # 记录错误但不使请求失败
        print(f"计算比率时出错：{e}")
    
    return ratios
```

### 历史趋势分析端点

```python
from datetime import datetime, timedelta

@app.get("/financial/{ticker}/trends")
async def get_financial_trends(
    ticker: str,
    metric: str = Query(..., description="要分析的指标 (revenue, net_income, assets)"),
    years: int = Query(5, description="年数", ge=2, le=10)
):
    """获取特定财务指标的历史趋势"""
    try:
        company = Company(ticker.upper())
        
        if not company.facts:
            raise HTTPException(status_code=404, detail=f"没有 {ticker} 的财务数据")
        
        # 根据指标确定要使用的报表
        if metric.lower() in ['revenue', 'net_income', 'operating_income']:
            stmt = company.income_statement(periods=years, annual=True)
        elif metric.lower() in ['assets', 'liabilities', 'equity']:
            stmt = company.balance_sheet(periods=years, annual=True)
        elif metric.lower() in ['operating_cash_flow', 'free_cash_flow']:
            stmt = company.cash_flow(periods=years, annual=True)
        else:
            raise HTTPException(status_code=400, detail=f"未知指标：{metric}")
        
        if not stmt:
            raise HTTPException(status_code=404, detail=f"没有指标数据：{metric}")
        
        # 查找请求的指标
        metric_item = stmt.find_item(metric)
        if not metric_item:
            # 尝试替代名称
            alt_names = {
                'revenue': ['Revenues', 'Total Revenue', 'Net Sales'],
                'net_income': ['Net Income', 'Net Earnings', 'Net Income (Loss)'],
                'assets': ['Total Assets', 'Assets'],
                'equity': ['Total Equity', 'Stockholders Equity', 'Total Stockholders Equity']
            }
            
            for alt_name in alt_names.get(metric.lower(), []):
                metric_item = stmt.find_item(alt_name)
                if metric_item:
                    break
        
        if not metric_item:
            raise HTTPException(status_code=404, detail=f"在财务报表中找不到指标“{metric}”")
        
        # 计算趋势
        trend_data = []
        values = []
        
        for period in reversed(stmt.periods):  # 按时间顺序
            value = metric_item.values.get(period)
            if value is not None:
                trend_data.append({
                    'period': period,
                    'value': value,
                    'display_value': metric_item.get_display_value(period)
                })
                values.append(value)
        
        # 计算增长率
        growth_rates = []
        if len(values) > 1:
            for i in range(1, len(values)):
                if values[i-1] != 0:
                    growth = ((values[i] - values[i-1]) / abs(values[i-1])) * 100
                    growth_rates.append(growth)
        
        return {
            'company': company.name,
            'ticker': ticker.upper(),
            'metric': metric,
            'periods_analyzed': len(trend_data),
            'trend_data': trend_data,
            'analytics': {
                'average_growth_rate': sum(growth_rates) / len(growth_rates) if growth_rates else None,
                'total_growth': ((values[-1] - values[0]) / abs(values[0])) * 100 if len(values) > 1 and values[0] != 0 else None,
                'compound_annual_growth_rate': (((values[-1] / values[0]) ** (1/(len(values)-1))) - 1) * 100 if len(values) > 1 and values[0] > 0 else None
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

### 批量公司比较端点

```python
@app.post("/financial/compare")
async def compare_companies(
    tickers: List[str],
    periods: int = Query(3, description="期间数", ge=1, le=5),
    metrics: List[str] = Query(['revenue', 'net_income'], description="要比较的指标")
):
    """比较多家公司的财务指标"""
    try:
        comparison_data = []
        
        for ticker in tickers:
            try:
                company = Company(ticker.upper())
                
                if not company.facts:
                    continue
                
                company_data = {
                    'ticker': ticker.upper(),
                    'name': company.name,
                    'metrics': {}
                }
                
                # 根据请求的指标获取报表
                income_stmt = company.income_statement(periods=periods, annual=True)
                balance_sheet = company.balance_sheet(periods=periods, annual=True)
                
                for metric in metrics:
                    if metric.lower() in ['revenue', 'net_income']:
                        stmt = income_stmt
                    else:
                        stmt = balance_sheet
                    
                    if stmt:
                        metric_item = stmt.find_item(metric)
                        if metric_item:
                            company_data['metrics'][metric] = {
                                'periods': stmt.periods,
                                'values': metric_item.values
                            }
                
                comparison_data.append(company_data)
                
            except Exception as e:
                print(f"处理 {ticker} 时出错：{e}")
                continue
        
        return {
            'comparison': comparison_data,
            'metadata': {
                'companies_compared': len(comparison_data),
                'periods_requested': periods,
                'metrics_requested': metrics
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

## 运行 API 服务器

```python
# 将以上代码另存为 financial_api.py 并运行：

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "financial_api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        title="财务数据 API"
    )

# 或从命令行运行：
# uvicorn financial_api:app --reload --host 0.0.0.0 --port 8000
```

## API 用法示例

### 获取 7 年的损益表数据

```bash
# 获取综合损益表数据
curl "http://localhost:8000/financial/AAPL/income?periods=7&annual=true&concise_format=false"

# 获取近期期间的季度数据
curl "http://localhost:8000/financial/AAPL/income?periods=12&annual=false&concise_format=true"
```

### 获取完整的财务概况

```bash
# 获取所有三个报表以及比率
curl "http://localhost:8000/financial/AAPL/comprehensive?periods=5&include_ratios=true"
```

### 分析收入趋势

```bash
# 获取 10 年收入趋势分析
curl "http://localhost:8000/financial/AAPL/trends?metric=revenue&years=10"
```

### 比较多家公司

```bash
# 比较各公司的收入和利润
curl -X POST "http://localhost:8000/financial/compare" \
     -H "Content-Type: application/json" \
     -d '{"tickers": ["AAPL", "MSFT", "GOOGL"], "periods": 5, "metrics": ["revenue", "net_income"]}'
```

## 客户端集成示例

### Python 客户端

```python
import requests
import pandas as pd

class FinancialDataClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
    
    def get_income_statement(self, ticker, periods=5, annual=True):
        """获取损益表数据"""
        response = requests.get(
            f"{self.base_url}/financial/{ticker}/income",
            params={'periods': periods, 'annual': annual}
        )
        return response.json() if response.status_code == 200 else None
    
    def get_comprehensive_data(self, ticker, periods=5):
        """获取所有财务报表"""
        response = requests.get(
            f"{self.base_url}/financial/{ticker}/comprehensive",
            params={'periods': periods, 'include_ratios': True}
        )
        return response.json() if response.status_code == 200 else None
    
    def get_trends(self, ticker, metric, years=5):
        """获取趋势分析"""
        response = requests.get(
            f"{self.base_url}/financial/{ticker}/trends",
            params={'metric': metric, 'years': years}
        )
        return response.json() if response.status_code == 200 else None

# 用法
client = FinancialDataClient()

# 获取苹果公司的财务数据
aapl_data = client.get_comprehensive_data('AAPL', periods=7)
print(f"检索到的数据期间：{aapl_data['periods']}")

# 获取收入趋势
revenue_trends = client.get_trends('AAPL', 'revenue', years=10)
print(f"10 年收入复合年增长率：{revenue_trends['analytics']['compound_annual_growth_rate']:.1f}%")
```

### JavaScript/Node.js 客户端

```javascript
class FinancialDataClient {
    constructor(baseUrl = 'http://localhost:8000') {
        this.baseUrl = baseUrl;
    }
    
    async getIncomeStatement(ticker, periods = 5, annual = true) {
        const response = await fetch(
            `${this.baseUrl}/financial/${ticker}/income?periods=${periods}&annual=${annual}`
        );
        return response.ok ? response.json() : null;
    }
    
    async getComprehensiveData(ticker, periods = 5) {
        const response = await fetch(
            `${this.baseUrl}/financial/${ticker}/comprehensive?periods=${periods}&include_ratios=true`
        );
        return response.ok ? response.json() : null;
    }
    
    async compareCompanies(tickers, periods = 3, metrics = ['revenue', 'net_income']) {
        const response = await fetch(`${this.baseUrl}/financial/compare`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({tickers, periods, metrics})
        });
        return response.ok ? response.json() : null;
    }
}

// 用法
const client = new FinancialDataClient();

// 获取多年数据
const msftData = await client.getComprehensiveData('MSFT', 7);
console.log(`检索到的数据期间：`, msftData.periods);

// 比较科技巨头
const comparison = await client.compareCompanies(['AAPL', 'MSFT', 'GOOGL', 'AMZN']);
console.log('比较数据：', comparison);
```

## 高级用例

### 构建财务仪表板

```python
# dashboard.py - Streamlit 财务仪表板
import streamlit as st
import requests
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

st.title("多年财务分析仪表板")

# 输入控件
ticker = st.text_input("公司股票代码", value="AAPL")
years = st.slider("数据年限", min_value=2, max_value=10, value=5)

if st.button("分析"):
    # 从我们的 API 获取数据
    client = FinancialDataClient()
    data = client.get_comprehensive_data(ticker, periods=years)
    
    if data:
        st.subheader(f"{data['company_info']['name']} ({ticker})")
        
        # 收入趋势图
        income_data = data['income_statement']
        revenue_concept = next((k for k in income_data.keys() if 'revenue' in k.lower()), None)
        
        if revenue_concept:
            revenue_item = income_data[revenue_concept]
            periods = data['periods']
            values = [revenue_item['values'][p]['raw_value'] for p in periods if p in revenue_item['values']]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=periods, y=values, mode='lines+markers', name='收入'))
            fig.update_layout(title='收入趋势', xaxis_title='期间', yaxis_title='收入 ($)')
            st.plotly_chart(fig)
        
        # 关键指标
        if data['key_metrics']:
            st.subheader("关键财务比率")
            for metric, value in data['key_metrics'].items():
                if isinstance(value, (int, float)):
                    st.metric(metric.replace('_', ' ').title(), f"{value:.2%}" if 'margin' in metric or 'ro' in metric else f"{value:.2f}")

# 使用以下命令运行：streamlit run dashboard.py
```

### 数据导出和分析

```python
def export_financial_data_to_excel(tickers, periods=5, filename="financial_data.xlsx"):
    """将多家公司的财务数据导出到 Excel"""
    import pandas as pd
    from openpyxl import Workbook
    from openpyxl.utils.dataframe import dataframe_to_rows
    
    client = FinancialDataClient()
    
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        for ticker in tickers:
            data = client.get_comprehensive_data(ticker, periods)
            
            if data:
                # 损益表
                income_df = _convert_api_data_to_dataframe(data['income_statement'], data['periods'])
                income_df.to_excel(writer, sheet_name=f'{ticker}_Income')
                
                # 资产负债表
                balance_df = _convert_api_data_to_dataframe(data['balance_sheet'], data['periods'])
                balance_df.to_excel(writer, sheet_name=f'{ticker}_Balance')
                
                # 现金流量表
                cashflow_df = _convert_api_data_to_dataframe(data['cash_flow'], data['periods'])
                cashflow_df.to_excel(writer, sheet_name=f'{ticker}_CashFlow')
    
    print(f"财务数据已导出到 {filename}")

def _convert_api_data_to_dataframe(statement_data, periods):
    """将 API 响应转换为 pandas DataFrame"""
    rows = []
    for concept, item_data in statement_data.items():
        row = {'concept': concept, 'label': item_data['label']}
        for period in periods:
            if period in item_data['values']:
                row[period] = item_data['values'][period]['raw_value']
        rows.append(row)
    
    return pd.DataFrame(rows)

# 导出数据进行分析
export_financial_data_to_excel(['AAPL', 'MSFT', 'GOOGL', 'AMZN'], periods=7)
```

## 最佳实践

### 错误处理和弹性

```python
import logging
from functools import wraps

def handle_api_errors(f):
    """用于一致 API 错误处理的装饰器"""
    @wraps(f)
    async def wrapper(*args, **kwargs):
        try:
            return await f(*args, **kwargs)
        except Exception as e:
            logging.error(f"API 错误在 {f.__name__}: {str(e)}")
            raise HTTPException(status_code=500, detail=f"内部服务器错误：{str(e)}")
    return wrapper

@app.get("/financial/{ticker}/income")
@handle_api_errors
async def get_income_statement_safe(ticker: str, periods: int = 4):
    # 具有自动错误处理的实现
    pass
```

### 缓存以提高性能

```python
from functools import lru_cache
from typing import Optional
import time

class CachedFinancialAPI:
    def __init__(self):
        self._cache = {}
        self._cache_ttl = 3600  # 1 小时
    
    def _get_cache_key(self, ticker: str, statement_type: str, periods: int, annual: bool):
        return f"{ticker}_{statement_type}_{periods}_{annual}"
    
    def _is_cache_valid(self, timestamp: float) -> bool:
        return time.time() - timestamp < self._cache_ttl
    
    @lru_cache(maxsize=100)
    def get_cached_company(self, ticker: str):
        """缓存公司对象以避免重复的 API 调用"""
        return Company(ticker)
    
    def get_financial_data(self, ticker: str, statement_type: str, periods: int, annual: bool):
        cache_key = self._get_cache_key(ticker, statement_type, periods, annual)
        
        # 检查缓存
        if cache_key in self._cache:
            data, timestamp = self._cache[cache_key]
            if self._is_cache_valid(timestamp):
                return data
        
        # 获取新数据
        company = self.get_cached_company(ticker)
        
        if statement_type == 'income':
            data = company.income_statement(periods=periods, annual=annual)
        elif statement_type == 'balance':
            data = company.balance_sheet(periods=periods, annual=annual)
        elif statement_type == 'cashflow':
            data = company.cash_flow(periods=periods, annual=annual)
        
        # 缓存结果
        self._cache[cache_key] = (data, time.time())
        
        return data

# 在端点中使用缓存的 API
cached_api = CachedFinancialAPI()

@app.get("/financial/{ticker}/income")
async def get_cached_income_statement(ticker: str, periods: int = 4, annual: bool = True):
    data = cached_api.get_financial_data(ticker, 'income', periods, annual)
    # ... 端点逻辑的其余部分
```

## 性能优化

### 批量处理多家公司

```python
import asyncio
import aiohttp
from concurrent.futures import ThreadPoolExecutor

async def process_companies_batch(tickers: List[str], periods: int = 5):
    """并行处理多家公司"""
    
    def get_company_data(ticker):
        try:
            company = Company(ticker)
            if company.facts:
                return {
                    'ticker': ticker,
                    'income': company.income_statement(periods=periods, annual=True),
                    'balance': company.balance_sheet(periods=periods, annual=True),
                    'cashflow': company.cash_flow(periods=periods, annual=True)
                }
        except Exception as e:
            print(f"处理 {ticker} 时出错：{e}")
        return None
    
    # 对 I/O 密集型操作使用 ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=10) as executor:
        loop = asyncio.get_event_loop()
        tasks = [
            loop.run_in_executor(executor, get_company_data, ticker) 
            for ticker in tickers
        ]
        results = await asyncio.gather(*tasks)
    
    return [r for r in results if r is not None]

@app.post("/financial/batch")
async def process_batch(tickers: List[str], periods: int = Query(5, le=10)):
    """并行处理多家公司"""
    results = await process_companies_batch(tickers, periods)
    return {
        'processed': len(results),
        'requested': len(tickers),
        'data': results
    }
```

## 部署注意事项

### 生产设置

```python
# production_config.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
import logging

def create_production_app():
    app = FastAPI(
        title="财务数据 API",
        description="生产财务数据服务",
        version="1.0.0",
        docs_url="/docs" if settings.DEBUG else None
    )
    
    # 添加中间件
    app.add_middleware(GZipMiddleware, minimum_size=1000)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["https://yourdomain.com"],
        allow_credentials=True,
        allow_methods=["GET", "POST"],
        allow_headers=["*"],
    )
    
    # 配置日志记录
    logging.basicConfig(level=logging.INFO)
    
    return app

app = create_production_app()

# 添加速率限制
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.get("/financial/{ticker}/income")
@limiter.limit("10/minute")
async def rate_limited_income_statement(request: Request, ticker: str):
    # 速率限制的端点实现
    pass
```

## 测试

### API 端点的单元测试

```python
# test_financial_api.py
import pytest
from fastapi.testclient import TestClient
from financial_api import app

client = TestClient(app)

def test_get_income_statement():
    """测试损益表端点"""
    response = client.get("/financial/AAPL/income?periods=3&annual=true")
    assert response.status_code == 200
    
    data = response.json()
    assert data['company_info']['ticker'] == 'AAPL'
    assert len(data['periods']) <= 3
    assert 'income_statement' in data or 'data' in data

def test_comprehensive_endpoint():
    """测试综合财务数据端点"""
    response = client.get("/financial/MSFT/comprehensive?periods=2&include_ratios=true")
    assert response.status_code == 200
    
    data = response.json()
    assert 'income_statement' in data
    assert 'balance_sheet' in data
    assert 'cash_flow' in data
    assert 'key_metrics' in data

def test_trends_analysis():
    """测试趋势端点"""
    response = client.get("/financial/GOOGL/trends?metric=revenue&years=5")
    assert response.status_code == 200
    
    data = response.json()
    assert 'trend_data' in data
    assert 'analytics' in data
    assert data['metric'] == 'revenue'

def test_company_comparison():
    """测试公司比较端点"""
    payload = {
        "tickers": ["AAPL", "MSFT"],
        "periods": 2,
        "metrics": ["revenue"]
    }
    response = client.post("/financial/compare", json=payload)
    assert response.status_code == 200
    
    data = response.json()
    assert len(data['comparison']) <= 2

def test_invalid_ticker():
    """测试无效股票代码的处理"""
    response = client.get("/financial/INVALIDTICKER/income")
    assert response.status_code == 404

# 使用以下命令运行：pytest test_financial_api.py -v
```

本综合指南提供了使用 EdgarTools 构建生产就绪的 FastAPI 服务所需的一切，用于访问多年财务报表数据。该实现包括错误处理、缓存、速率限制以及用于构建财务分析应用程序的广泛示例。
