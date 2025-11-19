#!/usr/bin/env python3
"""
FEAT-004 演示：增强参数验证

这展示了增强的参数验证框架如何将 EdgarTools 的错误处理从通用消息转换为智能、有用的指导。
"""

import sys
from pathlib import Path

# 将 edgar 添加到路径中
sys.path.insert(0, str(Path(__file__).parent / "edgar"))

from edgar.enums import (
    ValidationError,
    enhanced_validate,
    validate_form_type,
    validate_period_type,
    FormType,
    PeriodType
)

def demo_before_and_after():
    """展示从旧验证到增强验证的改进。"""
    print("🔄 之前 vs 之后：验证改进")
    print("=" * 60)
    
    print("之前（通用错误）：")
    print("  输入: '10-X' -> ValueError: 无效的表单类型")
    print("  输入: 'anual' -> ValueError: 无效的周期")
    print("  输入: 123 -> TypeError: 期望 str")
    print()
    
    print("之后（带有指导的增强错误）：")
    
    test_cases = [
        (validate_form_type, "10-X", "表单类型"),
        (validate_period_type, "anual", "周期类型"),
        (validate_form_type, 123, "错误类型")
    ]
    
    for validator, test_input, description in test_cases:
        try:
            validator(test_input)
        except (ValidationError, TypeError) as e:
            print(f"  输入: '{test_input}' ({description}):")
            print(f"    -> {e}")
        print()

def demo_smart_typo_detection():
    """演示智能拼写错误检测和建议。"""
    print("🔍 智能拼写错误检测与建议")
    print("=" * 60)
    
    print("自动检测到的常见拼写错误：")
    
    typo_cases = [
        # 表单类型拼写错误
        (validate_form_type, [
            ("10k", "缺少连字符"),
            ("10-k", "大小写错误"),
            ("10-X", "字母错误"),
            ("def14a", "缺少空格"),
            ("8K", "大小写错误")
        ]),
        # 周期类型拼写错误  
        (validate_period_type, [
            ("anual", "缺少字母"),
            ("quartly", "拼写错误"),
            ("montly", "缺少字母"),
            ("Annual", "大小写错误")
        ])
    ]
    
    for validator, cases in typo_cases:
        validator_name = validator.__name__.replace('validate_', '').replace('_', ' ').title()
        print(f"\n{validator_name} 拼写错误:")
        
        for typo, description in cases:
            try:
                validator(typo)
            except ValidationError as e:
                print(f"  '{typo}' ({description}) -> {str(e).split('.')[0]}.")

def demo_contextual_help():
    """展示上下文提示如何提供额外指导。"""
    print("\n🎯 上下文感知帮助消息")
    print("=" * 60)
    
    print("增强验证提供上下文以更好地理解：")
    
    try:
        validate_form_type("unknown")
    except ValidationError as e:
        print(f"\n表单类型上下文:")
        print(f"  {e}")
        
    try:
        validate_period_type("unknown")
    except ValidationError as e:
        print(f"\n周期类型上下文:")
        print(f"  {e}")

def demo_different_error_scenarios():
    """展示不同类型的验证错误。"""
    print("\n📚 不同错误场景")
    print("=" * 60)
    
    scenarios = [
        ("有建议的近似匹配", validate_form_type, "10-X"),
        ("多个建议", validate_form_type, "10-"),  
        ("没有近似匹配", validate_form_type, "xyz123"),
        ("完全错误的类型", validate_form_type, 42),
        ("None 值", validate_form_type, None),
        ("空字符串", validate_form_type, "")
    ]
    
    for scenario_name, validator, test_input in scenarios:
        print(f"\n{scenario_name}:")
        try:
            validator(test_input)
        except (ValidationError, TypeError) as e:
            print(f"  输入: {repr(test_input)}")
            print(f"  错误: {e}")

def demo_enum_vs_string_consistency():
    """展示枚举和字符串验证是一致的。"""
    print("\n⚖️ 枚举与字符串一致性")
    print("=" * 60)
    
    print("枚举和字符串输入都始终如一地工作：")
    
    # 有效情况
    form_enum_result = validate_form_type(FormType.ANNUAL_REPORT)
    form_string_result = validate_form_type("10-K")
    period_enum_result = validate_period_type(PeriodType.ANNUAL)
    period_string_result = validate_period_type("annual")
    
    print(f"  FormType.ANNUAL_REPORT -> '{form_enum_result}'")
    print(f"  '10-K' -> '{form_string_result}'")
    print(f"  PeriodType.ANNUAL -> '{period_enum_result}'")
    print(f"  'annual' -> '{period_string_result}'")
    
    print("\n错误处理也始终如一：")
    
    # 错误情况
    for invalid_input in ["invalid", 123]:
        for validator_name, validator in [("Form", validate_form_type), ("Period", validate_period_type)]:
            try:
                validator(invalid_input)
            except (ValidationError, TypeError) as e:
                error_type = "ValidationError" if isinstance(e, ValidationError) else "TypeError"
                print(f"  {validator_name} + {repr(invalid_input)} -> {error_type}")

def demo_real_world_usage():
    """展示增强验证的实际使用场景。"""
    print("\n🌍 实际使用示例")
    print("=" * 60)
    
    def mock_get_filings(form, period="annual"):
        """使用增强验证的模拟函数。"""
        validated_form = validate_form_type(form)
        validated_period = validate_period_type(period)
        return f"获取 {validated_period} {validated_form} 文件..."
    
    print("带有增强验证的函数：")
    print("def get_filings(form, period='annual'):")
    print("    validated_form = validate_form_type(form)")
    print("    validated_period = validate_period_type(period)")
    print("    return f'获取 {validated_period} {validated_form} 文件...'")
    
    # 展示成功案例
    print("\n成功调用：")
    success_cases = [
        (FormType.ANNUAL_REPORT, "annual"),
        ("10-Q", PeriodType.QUARTERLY),
        ("8-K", "ttm")
    ]
    
    for form, period in success_cases:
        result = mock_get_filings(form, period)
        print(f"  get_filings({repr(form)}, {repr(period)}) -> '{result}'")
    
    # 展示错误指导
    print("\n带有有用指导的错误场景：")
    error_cases = [
        ("10k", "annual"),    # 表单拼写错误
        ("10-K", "anual"),    # 周期拼写错误
        ("unknown", "annual") # 无效表单
    ]
    
    for form, period in error_cases:
        try:
            mock_get_filings(form, period)
        except ValidationError as e:
            print(f"  get_filings('{form}', '{period}') -> ValidationError:")
            print(f"    {e}")
            break  # 只显示一个示例

def demo_performance_characteristics():
    """展示增强验证的良好性能。"""
    print("\n⚡ 性能特征")  
    print("=" * 60)
    
    import time
    
    # 测试验证速度
    iterations = 5000
    
    # 测试成功验证（快速路径）
    start_time = time.time()
    for _ in range(iterations):
        validate_form_type("10-K")  # 有效输入
    success_time = time.time() - start_time
    
    # 测试拼写错误检测（较慢路径）
    start_time = time.time()
    for _ in range(iterations):
        try:
            validate_form_type("10-X")  # 需要建议的无效输入
        except ValidationError:
            pass
    error_time = time.time() - start_time
    
    print(f"对 {iterations} 次验证的性能：")
    print(f"  有效输入（快速路径）：{success_time:.3f}s （每次 {success_time/iterations*1000:.2f}ms）")
    print(f"  无效输入（带建议）：{error_time:.3f}s （每次 {error_time/iterations*1000:.2f}ms）")
    print(f"  性能 {'优秀' if error_time < 1.0 else '良好' if error_time < 5.0 else '可接受'}")
    
    print("\n验证开销对于生产使用来说是最小的。")

def demo_developer_experience_improvements():
    """展示这如何改善整体开发者体验。"""
    print("\n💡 开发者体验改进")
    print("=" * 60)
    
    print("FEAT-004 改变了开发体验：")
    
    improvements = [
        ("❌ 令人沮丧", "✅ 有帮助", 
         "通用的'无效输入'错误", "带有'你是不是想说？'指导的智能建议"),
        ("❌ 耗时", "✅ 高效",
         "在文档中查找有效选项", "错误消息显示有效选项和建议"),
        ("❌ 令人生畏", "✅ 有教育意义", 
         "神秘的错误消息吓跑初学者", "清晰的解释教授正确用法"),
        ("❌ 不一致", "✅ 专业",
         "不同函数之间的不同错误样式", "一致、完善的错误处理"),
        ("❌ 基本", "✅ 智能",
         "简单的字符串匹配", "模糊匹配检测拼写错误和意图")
    ]
    
    for old_label, new_label, old_desc, new_desc in improvements:
        print(f"\n  {old_label} {old_desc}")
        print(f"  {new_label} {new_desc}")
    
    print("\n结果：EdgarTools 感觉更专业、更用户友好！")

def main():
    """运行所有演示。"""
    print("🚀 FEAT-004：增强参数验证演示")
    print("转换 EdgarTools 错误处理")
    print("=" * 70)
    print()
    
    demo_before_and_after()
    demo_smart_typo_detection()
    demo_contextual_help()
    demo_different_error_scenarios()
    demo_enum_vs_string_consistency()
    demo_real_world_usage()
    demo_performance_characteristics()
    demo_developer_experience_improvements()
    
    print("\n🎉 FEAT-004 演示完成！")
    print("\n主要成就：")
    print("  🔍 带有模糊匹配的智能拼写错误检测")
    print("  💬 上下文感知、有教育意义的错误消息")
    print("  ⚡ 生产使用中的快速性能")
    print("  🔄 保持完全向后兼容性")
    print("  🎯 增强所有参数的开发者体验")
    print("  ⚖️ 一致的错误处理框架")
    
    print("\nFEAT-004 通过将令人沮丧的验证错误转化为有用的学习体验，实现了 EdgarTools 的'愉悦用户体验'原则！")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
