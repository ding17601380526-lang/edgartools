# EdgarTools 概念级标准化计划

## 当前状态分析

EdgarTools 已经拥有**复杂的标准化基础设施**：

1.  **XBRL 标准化包** (`edgar.xbrl.standardization`)：
    *   `StandardConcept` 枚举，包含 100 多个预定义概念
    *   `ConceptMapper` 具有基于机器学习的推断（相似性匹配）
    *   `MappingStore` 包含 352 行概念映射
    *   支持公司特定映射
    *   从备案模式中自动学习

2.  **Facts API 集成** (`edgar.entity.entity_facts`)：
    *   原始 SEC CompanyFacts API 数据
    *   单位标准化 (`_clean_unit()`) 
    *   目前没有概念标准化

3.  **财务模块** (`edgar.financials`)：
    *   使用 `_get_standardized_concept_value()`
    *   关键指标的基于模式的标签匹配
    *   限于特定的财务比率

## 差距分析

**✅ 运行良好：**
*   XBRL 包具有全面的概念标准化
*   具有优先级系统的公司特定映射
*   具有置信度评分的基于机器学习的概念推断
*   广泛的映射数据库（352 行）

**❌ 缺少什么：**
*   Facts API 不使用 XBRL 标准化
*   没有跨数据源的统一标准化
*   包之间的集成有限
*   没有面向用户的标准化控制

## 拟议实施计划

### 阶段 1：将 XBRL 标准化桥接到 Facts API

**1.1 增强 EntityFacts 的标准化功能**
```python
# edgar/entity/entity_facts.py - 添加标准化支持
class EntityFacts:
    def __init__(self, cik: int, name: str, facts: List[FinancialFact], enable_standardization: bool = True):
        self._standardization_enabled = enable_standardization
        if enable_standardization:
            from edgar.xbrl.standardization import initialize_default_mappings, ConceptMapper
            self._mapping_store = initialize_default_mappings()
            self._concept_mapper = ConceptMapper(self._mapping_store)

    def get_standardized_fact(self, standard_concept: str, period: Optional[str] = None) -> Optional[FinancialFact]:
        """使用标准化概念名称获取事实。"""
        if not self._standardization_enabled:
            return self.get_fact(standard_concept, period)
        
        # 将标准概念映射到公司概念
        company_concepts = self._mapping_store.get_company_concepts(standard_concept)
        
        for concept in company_concepts:
            fact = self.get_fact(concept, period)
            if fact:
                # 创建标准化副本
                std_fact = fact.copy()
                std_fact.concept = standard_concept
                std_fact.label = standard_concept
                return std_fact
        
        return None
```

**1.2 添加标准化查询接口**
```python
# edgar/entity/query.py - 增强 FactQuery
class FactQuery:
    def by_standard_concept(self, standard_concept: str, exact: bool = True) -> 'FactQuery':
        """按标准化概念名称过滤。"""
        if hasattr(self._entity_facts, '_concept_mapper'):
            # 获取映射到此标准概念的所有公司概念
            company_concepts = self._entity_facts._mapping_store.get_company_concepts(standard_concept)
            # 按这些概念中的任何一个进行过滤
            return self.by_concept_list(list(company_concepts), exact=exact)
        else:
            # 回退到直接概念匹配
            return self.by_concept(standard_concept, exact=exact)
```

### 阶段 2：统一标准化配置

**2.1 全局标准化设置**
```python
# edgar/core.py - 添加标准化控制
_standardization_enabled = True
_standardization_mode = "aggressive"  # "conservative", "aggressive", "strict"

def enable_standardization(mode: str = "aggressive"):
    """全局启用概念标准化。"""
    global _standardization_enabled, _standardization_mode
    _standardization_enabled = True
    _standardization_mode = mode

def disable_standardization():
    """全局禁用概念标准化。"""
    global _standardization_enabled
    _standardization_enabled = False

def get_standardization_config():
    return {
        'enabled': _standardization_enabled,
        'mode': _standardization_mode
    }
```

**2.2 增强概念映射**
```python
# edgar/xbrl/standardization/core.py - 扩展映射功能
class ConceptMapper:
    def get_all_standard_concepts_for_company(self, cik: int) -> Dict[str, List[str]]:
        """获取特定公司可用的所有标准化概念。"""
        # 分析公司的实际概念并返回映射
        
    def suggest_mappings(self, unknown_concepts: List[str], context: Dict = None) -> Dict[str, List[Tuple[str, float]]]:
        """为未知概念建议标准概念映射。"""
        # 具有置信度评分的基于机器学习的建议
        
    def validate_mapping_quality(self, cik: int) -> Dict[str, Any]:
        """评估公司映射质量和覆盖率。"""
        # 返回覆盖率统计、置信度评分、缺失概念
```

### 阶段 3：面向用户的标准化 API

**3.1 标准化事实接口**
```python
# edgar/standardization/__init__.py - 新的顶级模块
from edgar.xbrl.standardization import StandardConcept, ConceptMapper, MappingStore

class StandardizedEntityFacts:
    """EntityFacts 的包装器，将标准化作为一流功能。"""
    
    def __init__(self, entity_facts: EntityFacts):
        self.raw_facts = entity_facts
        self._mapper = ConceptMapper(initialize_default_mappings())
    
    def revenue(self, period: str = None) -> Optional[FinancialFact]:
        """使用标准化概念映射获取收入。"""
        return self.get_fact(StandardConcept.REVENUE, period)
    
    def net_income(self, period: str = None) -> Optional[FinancialFact]:
        """使用标准化概念映射获取净收入。"""
        return self.get_fact(StandardConcept.NET_INCOME, period)
    
    def get_fact(self, standard_concept: StandardConcept, period: str = None) -> Optional[FinancialFact]:
        """按标准概念枚举获取事实。"""
        return self.raw_facts.get_standardized_fact(standard_concept.value, period)
        
    def available_concepts(self) -> List[StandardConcept]:
        """获取此公司可用的所有标准概念。"""
        # 返回公司概念和标准映射的交集
```

**3.2 易于比较的接口**
```python
# 跨公司标准化比较
def compare_companies(tickers: List[str], concepts: List[StandardConcept], periods: int = 4) -> pd.DataFrame:
    """比较多家公司的标准化概念。"""
    data = []
    for ticker in tickers:
        company = Company(ticker)
        std_facts = StandardizedEntityFacts(company.facts)
        
        for concept in concepts:
            for i in range(periods):
                fact = std_facts.get_fact(concept, period_offset=i)
                if fact:
                    data.append({
                        'company': ticker,
                        'concept': concept.value,
                        'period': f"{fact.fiscal_year}-{fact.fiscal_period}",
                        'value': fact.numeric_value,
                        'unit': fact.unit
                    })
    
    return pd.DataFrame(data).pivot_table(
        index=["concept", "period"],
        columns='company',
        values='value'
    )
```

### 阶段 4：增强学习和质量

**4.1 自动化概念发现**
```python
# edgar/xbrl/standardization/learning.py
class ConceptLearner:
    def discover_new_concepts(self, companies: List[str]) -> Dict[str, List[str]]:
        """发现标准映射中未包含的常用概念。"""
        
    def validate_existing_mappings(self) -> Dict[str, float]:
        """验证样本公司的映射准确性。"""
        
    def suggest_new_standard_concepts(self, threshold: float = 0.1) -> List[str]:
        """根据使用频率建议新的标准概念。"""
```

**4.2 质量指标**
```python
# 标准化质量指标
class StandardizationQuality:
    def coverage_score(self, cik: int) -> float:
        """具有标准映射的公司概念百分比。"""
        
    def confidence_score(self, cik: int) -> float:
        """应用映射的平均置信度。"""
        
    def consistency_score(self, concept: str, companies: List[int]) -> float:
        """概念在公司之间映射的一致性。"""
```

## 集成计划

### 步骤 1：最小集成（第 1 周）
*   向 `EntityFacts` 添加 `enable_standardization=True` 参数
*   实现 `get_standardized_fact()` 方法
*   使用 AAPL、MSFT、TSLA 进行基本测试

### 步骤 2：增强查询接口（第 2 周）
*   使用 `by_standard_concept()` 扩展 `FactQuery`
*   将标准化添加到收入/资产负债/现金流量表方法
*   文档和示例

### 步骤 3：面向用户的 API（第 3 周）
*   创建 `StandardizedEntityFacts` 包装器
*   实现跨公司比较工具
*   将标准化控制添加到 `edgar.core`

### 步骤 4：高级功能（第 4 周）
*   学习管道集成
*   质量指标和验证
*   性能优化和缓存

## 使用示例

```python
# 全局启用标准化
import edgar
edgar.enable_standardization(mode="aggressive")

# 标准概念访问
company = edgar.Company("AAPL")
facts = company.facts

# 按标准概念访问
revenue = facts.get_standardized_fact("Revenue")
net_income = facts.get_standardized_fact("Net Income")

# 增强查询与标准化
revenue_series = facts.query().by_standard_concept("Revenue").latest(4).to_dataframe()

# 跨公司比较
comparison = edgar.compare_companies(
    tickers=["AAPL", "MSFT", "GOOGL"],
    concepts=[StandardConcept.REVENUE, StandardConcept.NET_INCOME],
    periods=4
)

# 质量评估
quality = edgar.assess_standardization_quality("AAPL")
print(f"Coverage: {quality['coverage']:.1%}")
print(f"Confidence: {quality['confidence']:.1%}")
```

## 这种方法的好处

1.  **利用现有基础设施**：使用已构建的全面 XBRL 标准化
2.  **向后兼容**：现有代码保持不变
3.  **选择性标准化**：用户可以根据需要启用/禁用
4.  **跨包集成**：统一 XBRL 和 Facts API 标准化
5.  **可扩展**：易于添加新的标准概念和映射
6.  **注重质量**：内置验证和置信度评分

该计划为将 EdgarTools 现有的复杂标准化功能提升到概念级别提供了途径，同时保持了库的简单性和用户友好性等核心原则。

## 实施背景

该计划是根据对 EdgarTools 现有标准化基础设施的分析制定的：

*   **XBRL 包**：全面的 `StandardConcept` 枚举、具有 ML 推断的 `ConceptMapper`、广泛的映射数据库（352 行）
*   **Facts API**：原始 SEC 数据，具有单位标准化但没有概念标准化
*   **财务模块**：关键指标的有限基于模式的标签匹配
*   **差距**：没有跨数据源或面向用户的控制的统一标准化

拟议的方法桥接了这些系统，以提供概念级标准化，同时保持 EdgarTools 的设计原则。
