"""
Python函数详解
包括函数定义、参数、返回值、作用域、装饰器等
"""

def basic_functions():
    """基本函数演示"""
    print("=== 基本函数 ===\n")
    
    # 简单函数
    def greet():
        """简单的问候函数"""
        return "Hello, World!"
    
    print("1. 简单函数:")
    print(f"  {greet()}")
    print()
    
    # 带参数的函数
    def greet_person(name):
        """带参数的问候函数"""
        return f"Hello, {name}!"
    
    print("2. 带参数的函数:")
    print(f"  {greet_person('张三')}")
    print()
    
    # 带默认参数的函数
    def greet_with_title(name, title="先生"):
        """带默认参数的函数"""
        return f"Hello, {title} {name}!"
    
    print("3. 带默认参数的函数:")
    print(f"  {greet_with_title('张三')}")
    print(f"  {greet_with_title('李四', '女士')}")
    print()

def parameter_types():
    """参数类型演示"""
    print("=== 参数类型 ===\n")
    
    # 位置参数和关键字参数
    def introduce(name, age, city="北京"):
        return f"我叫{name}，今年{age}岁，来自{city}"
    
    print("1. 位置参数和关键字参数:")
    print(f"  {introduce('张三', 25)}")
    print(f"  {introduce('李四', 30, '上海')}")
    print(f"  {introduce(name='王五', age=28, city='广州')}")
    print(f"  {introduce('赵六', age=32, city='深圳')}")
    print()
    
    # 可变位置参数 *args
    def sum_numbers(*args):
        """计算任意数量数字的和"""
        total = 0
        for num in args:
            total += num
        return total
    
    print("2. 可变位置参数 *args:")
    print(f"  sum_numbers(1, 2, 3): {sum_numbers(1, 2, 3)}")
    print(f"  sum_numbers(1, 2, 3, 4, 5): {sum_numbers(1, 2, 3, 4, 5)}")
    print()
    
    # 可变关键字参数 **kwargs
    def create_profile(**kwargs):
        """创建用户档案"""
        profile = "用户档案:\n"
        for key, value in kwargs.items():
            profile += f"  {key}: {value}\n"
        return profile
    
    print("3. 可变关键字参数 **kwargs:")
    print(create_profile(name="张三", age=25, city="北京", job="工程师"))
    
    # 混合参数
    def complex_function(required, default="默认值", *args, **kwargs):
        """混合参数函数"""
        result = f"必需参数: {required}\n"
        result += f"默认参数: {default}\n"
        result += f"位置参数: {args}\n"
        result += f"关键字参数: {kwargs}\n"
        return result
    
    print("4. 混合参数:")
    print(complex_function("必需", "自定义", 1, 2, 3, name="张三", age=25))

def return_values():
    """返回值演示"""
    print("=== 返回值 ===\n")
    
    # 单个返回值
    def square(x):
        return x ** 2
    
    print("1. 单个返回值:")
    print(f"  square(5): {square(5)}")
    print()
    
    # 多个返回值
    def divide_and_remainder(a, b):
        """返回商和余数"""
        quotient = a // b
        remainder = a % b
        return quotient, remainder
    
    print("2. 多个返回值:")
    q, r = divide_and_remainder(17, 5)
    print(f"  17 ÷ 5 = {q} 余 {r}")
    print()
    
    # 返回不同类型
    def analyze_text(text):
        """分析文本"""
        return {
            "length": len(text),
            "words": text.split(),
            "word_count": len(text.split()),
            "uppercase": text.upper()
        }
    
    print("3. 返回字典:")
    result = analyze_text("Hello Python World")
    for key, value in result.items():
        print(f"  {key}: {value}")
    print()

def scope_examples():
    """作用域演示"""
    print("=== 作用域 ===\n")
    
    # 全局变量
    global_var = "我是全局变量"
    
    def outer_function():
        # 外层函数变量
        outer_var = "我是外层函数变量"
        
        def inner_function():
            # 内层函数变量
            inner_var = "我是内层函数变量"
            print(f"    内层函数访问: {global_var}")
            print(f"    内层函数访问: {outer_var}")
            print(f"    内层函数访问: {inner_var}")
        
        print(f"  外层函数访问: {global_var}")
        print(f"  外层函数访问: {outer_var}")
        inner_function()
    
    print("1. 作用域层次:")
    outer_function()
    print()
    
    # global关键字
    counter = 0
    
    def increment():
        global counter
        counter += 1
        return counter
    
    print("2. global关键字:")
    print(f"  初始值: {counter}")
    print(f"  第一次调用: {increment()}")
    print(f"  第二次调用: {increment()}")
    print(f"  全局变量: {counter}")
    print()
    
    # nonlocal关键字
    def outer():
        x = 10
        
        def inner():
            nonlocal x
            x += 1
            return x
        
        return inner
    
    print("3. nonlocal关键字:")
    func = outer()
    print(f"  第一次调用: {func()}")
    print(f"  第二次调用: {func()}")
    print()

def lambda_functions():
    """Lambda函数演示"""
    print("=== Lambda函数 ===\n")
    
    # 基本lambda
    square = lambda x: x ** 2
    print("1. 基本lambda:")
    print(f"  square(5): {square(5)}")
    print()
    
    # lambda与内置函数
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    print("2. lambda与内置函数:")
    print(f"  原列表: {numbers}")
    
    # filter
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"  偶数: {evens}")
    
    # map
    squares = list(map(lambda x: x ** 2, numbers[:5]))
    print(f"  前5个数的平方: {squares}")
    
    # sorted
    words = ["python", "java", "c", "javascript", "go"]
    sorted_by_length = sorted(words, key=lambda x: len(x))
    print(f"  按长度排序: {sorted_by_length}")
    print()

def higher_order_functions():
    """高阶函数演示"""
    print("=== 高阶函数 ===\n")
    
    # 函数作为参数
    def apply_operation(numbers, operation):
        """对数字列表应用操作"""
        return [operation(x) for x in numbers]
    
    def double(x):
        return x * 2
    
    def cube(x):
        return x ** 3
    
    numbers = [1, 2, 3, 4, 5]
    print("1. 函数作为参数:")
    print(f"  原数字: {numbers}")
    print(f"  双倍: {apply_operation(numbers, double)}")
    print(f"  立方: {apply_operation(numbers, cube)}")
    print()
    
    # 函数作为返回值
    def create_multiplier(factor):
        """创建乘法器函数"""
        def multiplier(x):
            return x * factor
        return multiplier
    
    print("2. 函数作为返回值:")
    double_func = create_multiplier(2)
    triple_func = create_multiplier(3)
    
    print(f"  double_func(5): {double_func(5)}")
    print(f"  triple_func(5): {triple_func(5)}")
    print()

def decorators_basic():
    """基础装饰器演示"""
    print("=== 基础装饰器 ===\n")
    
    # 简单装饰器
    def timer_decorator(func):
        """计时装饰器"""
        import time
        
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            print(f"  函数 {func.__name__} 执行时间: {end_time - start_time:.4f}秒")
            return result
        return wrapper
    
    @timer_decorator
    def slow_function():
        """模拟慢函数"""
        import time
        time.sleep(0.1)
        return "完成"
    
    print("1. 计时装饰器:")
    result = slow_function()
    print(f"  结果: {result}")
    print()
    
    # 带参数的装饰器
    def repeat(times):
        """重复执行装饰器"""
        def decorator(func):
            def wrapper(*args, **kwargs):
                results = []
                for i in range(times):
                    result = func(*args, **kwargs)
                    results.append(result)
                    print(f"  第{i+1}次执行: {result}")
                return results
            return wrapper
        return decorator
    
    @repeat(3)
    def greet(name):
        return f"Hello, {name}!"
    
    print("2. 重复执行装饰器:")
    greet("Python")
    print()

def practical_examples():
    """实际应用示例"""
    print("=== 实际应用示例 ===\n")
    
    # 示例1: 计算器
    def calculator():
        """简单计算器"""
        def add(a, b):
            return a + b
        
        def subtract(a, b):
            return a - b
        
        def multiply(a, b):
            return a * b
        
        def divide(a, b):
            if b == 0:
                return "错误: 除数不能为零"
            return a / b
        
        operations = {
            "+": add,
            "-": subtract,
            "*": multiply,
            "/": divide
        }
        
        return operations
    
    print("1. 计算器示例:")
    calc = calculator()
    test_cases = [
        (10, 5, "+"),
        (10, 5, "-"),
        (10, 5, "*"),
        (10, 5, "/"),
        (10, 0, "/")
    ]
    
    for a, b, op in test_cases:
        result = calc[op](a, b)
        print(f"  {a} {op} {b} = {result}")
    print()
    
    # 示例2: 缓存装饰器
    def memoize(func):
        """缓存装饰器"""
        cache = {}
        
        def wrapper(*args):
            if args in cache:
                print(f"  从缓存获取 {args}: {cache[args]}")
                return cache[args]
            
            result = func(*args)
            cache[args] = result
            print(f"  计算并缓存 {args}: {result}")
            return result
        
        return wrapper
    
    @memoize
    def fibonacci(n):
        """斐波那契数列"""
        if n <= 1:
            return n
        return fibonacci(n-1) + fibonacci(n-2)
    
    print("2. 缓存装饰器示例:")
    print(f"  fibonacci(5) = {fibonacci(5)}")
    print(f"  fibonacci(5) = {fibonacci(5)}")  # 第二次调用使用缓存
    print()

if __name__ == "__main__":
    basic_functions()
    parameter_types()
    return_values()
    scope_examples()
    lambda_functions()
    higher_order_functions()
    decorators_basic()
    practical_examples()