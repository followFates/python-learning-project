"""
Python装饰器详解
包括函数装饰器、类装饰器、装饰器工厂等
"""

import time
import functools
from typing import Callable, Any

def simple_decorator(func):
    """简单装饰器示例"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"调用函数: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"函数 {func.__name__} 执行完成")
        return result
    return wrapper

def timer(func):
    """计时装饰器"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"函数 {func.__name__} 执行时间: {end_time - start_time:.4f}秒")
        return result
    return wrapper

def retry(max_attempts=3, delay=1):
    """重试装饰器工厂"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        print(f"第{attempt + 1}次尝试失败: {e}")
                        print(f"等待{delay}秒后重试...")
                        time.sleep(delay)
                    else:
                        print(f"所有{max_attempts}次尝试都失败了")
            
            raise last_exception
        return wrapper
    return decorator

def validate_types(**expected_types):
    """类型验证装饰器"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 获取函数签名
            import inspect
            sig = inspect.signature(func)
            bound_args = sig.bind(*args, **kwargs)
            bound_args.apply_defaults()
            
            # 验证参数类型
            for param_name, expected_type in expected_types.items():
                if param_name in bound_args.arguments:
                    value = bound_args.arguments[param_name]
                    if not isinstance(value, expected_type):
                        raise TypeError(
                            f"参数 {param_name} 期望类型 {expected_type.__name__}, "
                            f"实际类型 {type(value).__name__}"
                        )
            
            return func(*args, **kwargs)
        return wrapper
    return decorator

def cache(max_size=128):
    """缓存装饰器"""
    def decorator(func):
        cache_dict = {}
        access_order = []
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 创建缓存键
            key = str(args) + str(sorted(kwargs.items()))
            
            if key in cache_dict:
                # 更新访问顺序
                access_order.remove(key)
                access_order.append(key)
                print(f"缓存命中: {func.__name__}{args}")
                return cache_dict[key]
            
            # 计算结果
            result = func(*args, **kwargs)
            
            # 如果缓存已满，删除最久未使用的项
            if len(cache_dict) >= max_size:
                oldest_key = access_order.pop(0)
                del cache_dict[oldest_key]
            
            # 添加到缓存
            cache_dict[key] = result
            access_order.append(key)
            print(f"缓存存储: {func.__name__}{args}")
            
            return result
        
        # 添加缓存管理方法
        wrapper.cache_info = lambda: {
            'size': len(cache_dict),
            'max_size': max_size,
            'keys': list(cache_dict.keys())
        }
        wrapper.cache_clear = lambda: (cache_dict.clear(), access_order.clear())
        
        return wrapper
    return decorator

def rate_limit(calls_per_second=1):
    """限流装饰器"""
    def decorator(func):
        last_called = [0.0]
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            time_since_last = now - last_called[0]
            min_interval = 1.0 / calls_per_second
            
            if time_since_last < min_interval:
                sleep_time = min_interval - time_since_last
                print(f"限流等待 {sleep_time:.2f} 秒...")
                time.sleep(sleep_time)
            
            last_called[0] = time.time()
            return func(*args, **kwargs)
        return wrapper
    return decorator

def log_calls(log_file=None):
    """调用日志装饰器"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            import datetime
            
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_message = f"[{timestamp}] 调用 {func.__name__} with args={args}, kwargs={kwargs}"
            
            if log_file:
                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(log_message + '\n')
            else:
                print(log_message)
            
            try:
                result = func(*args, **kwargs)
                success_message = f"[{timestamp}] {func.__name__} 成功返回: {result}"
                
                if log_file:
                    with open(log_file, 'a', encoding='utf-8') as f:
                        f.write(success_message + '\n')
                else:
                    print(success_message)
                
                return result
            except Exception as e:
                error_message = f"[{timestamp}] {func.__name__} 抛出异常: {e}"
                
                if log_file:
                    with open(log_file, 'a', encoding='utf-8') as f:
                        f.write(error_message + '\n')
                else:
                    print(error_message)
                
                raise
        return wrapper
    return decorator

class CountCalls:
    """类装饰器：统计函数调用次数"""
    
    def __init__(self, func):
        self.func = func
        self.count = 0
        functools.update_wrapper(self, func)
    
    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"函数 {self.func.__name__} 被调用第 {self.count} 次")
        return self.func(*args, **kwargs)
    
    def get_count(self):
        return self.count
    
    def reset_count(self):
        self.count = 0

class Singleton:
    """单例装饰器"""
    
    def __init__(self, cls):
        self.cls = cls
        self.instance = None
    
    def __call__(self, *args, **kwargs):
        if self.instance is None:
            self.instance = self.cls(*args, **kwargs)
        return self.instance

def property_decorator_example():
    """属性装饰器示例"""
    
    class Temperature:
        def __init__(self):
            self._celsius = 0
        
        @property
        def celsius(self):
            """摄氏度"""
            return self._celsius
        
        @celsius.setter
        def celsius(self, value):
            if value < -273.15:
                raise ValueError("温度不能低于绝对零度")
            self._celsius = value
        
        @property
        def fahrenheit(self):
            """华氏度"""
            return self._celsius * 9/5 + 32
        
        @fahrenheit.setter
        def fahrenheit(self, value):
            self.celsius = (value - 32) * 5/9
        
        @property
        def kelvin(self):
            """开尔文"""
            return self._celsius + 273.15
    
    return Temperature

# 示例函数
@simple_decorator
def greet(name):
    """问候函数"""
    return f"Hello, {name}!"

@timer
def slow_function():
    """慢函数"""
    time.sleep(0.1)
    return "完成"

@retry(max_attempts=3, delay=0.5)
def unreliable_function(success_rate=0.3):
    """不可靠的函数"""
    import random
    if random.random() < success_rate:
        return "成功"
    else:
        raise Exception("随机失败")

@validate_types(name=str, age=int, height=float)
def create_person(name, age, height=170.0):
    """创建人员信息"""
    return {"name": name, "age": age, "height": height}

@cache(max_size=3)
def fibonacci(n):
    """斐波那契数列（带缓存）"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

@rate_limit(calls_per_second=2)
def api_call(data):
    """模拟API调用"""
    return f"处理数据: {data}"

@log_calls()
def divide(a, b):
    """除法函数"""
    return a / b

@CountCalls
def count_example():
    """计数示例函数"""
    return "被调用了"

@Singleton
class DatabaseConnection:
    """数据库连接单例"""
    
    def __init__(self):
        print("创建数据库连接")
        self.connected = True
    
    def query(self, sql):
        return f"执行查询: {sql}"

def demonstrate_basic_decorators():
    """演示基础装饰器"""
    print("=== 基础装饰器演示 ===\n")
    
    print("1. 简单装饰器:")
    result = greet("Python")
    print(f"结果: {result}")
    print()
    
    print("2. 计时装饰器:")
    result = slow_function()
    print(f"结果: {result}")
    print()

def demonstrate_decorator_factories():
    """演示装饰器工厂"""
    print("=== 装饰器工厂演示 ===\n")
    
    print("1. 重试装饰器:")
    try:
        result = unreliable_function(0.8)  # 80%成功率
        print(f"结果: {result}")
    except Exception as e:
        print(f"最终失败: {e}")
    print()
    
    print("2. 类型验证装饰器:")
    try:
        person = create_person("张三", 25, 175.5)
        print(f"创建成功: {person}")
        
        # 这会引发类型错误
        create_person("李四", "25")
    except TypeError as e:
        print(f"类型错误: {e}")
    print()
    
    print("3. 缓存装饰器:")
    print(f"fibonacci(5) = {fibonacci(5)}")
    print(f"fibonacci(5) = {fibonacci(5)}")  # 使用缓存
    print(f"缓存信息: {fibonacci.cache_info()}")
    print()
    
    print("4. 限流装饰器:")
    for i in range(3):
        result = api_call(f"数据{i}")
        print(f"结果: {result}")
    print()

def demonstrate_class_decorators():
    """演示类装饰器"""
    print("=== 类装饰器演示 ===\n")
    
    print("1. 调用计数装饰器:")
    count_example()
    count_example()
    count_example()
    print(f"总调用次数: {count_example.get_count()}")
    print()
    
    print("2. 单例装饰器:")
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    print(f"db1 is db2: {db1 is db2}")  # 应该是True
    print(f"查询结果: {db1.query('SELECT * FROM users')}")
    print()

def demonstrate_property_decorators():
    """演示属性装饰器"""
    print("=== 属性装饰器演示 ===\n")
    
    Temperature = property_decorator_example()
    temp = Temperature()
    
    print("温度转换:")
    temp.celsius = 25
    print(f"摄氏度: {temp.celsius}°C")
    print(f"华氏度: {temp.fahrenheit:.1f}°F")
    print(f"开尔文: {temp.kelvin:.1f}K")
    
    temp.fahrenheit = 86
    print(f"设置华氏度86°F后，摄氏度: {temp.celsius:.1f}°C")
    
    try:
        temp.celsius = -300  # 低于绝对零度
    except ValueError as e:
        print(f"温度错误: {e}")
    print()

def demonstrate_logging_decorator():
    """演示日志装饰器"""
    print("=== 日志装饰器演示 ===\n")
    
    print("正常调用:")
    result = divide(10, 2)
    print()
    
    print("异常调用:")
    try:
        divide(10, 0)
    except ZeroDivisionError:
        print("捕获到除零异常")
    print()

def chained_decorators_example():
    """链式装饰器示例"""
    print("=== 链式装饰器演示 ===\n")
    
    @timer
    @cache(max_size=5)
    @log_calls()
    def expensive_calculation(n):
        """昂贵的计算"""
        time.sleep(0.1)  # 模拟耗时操作
        return n ** 2
    
    print("第一次调用:")
    result1 = expensive_calculation(5)
    print(f"结果: {result1}")
    print()
    
    print("第二次调用（使用缓存）:")
    result2 = expensive_calculation(5)
    print(f"结果: {result2}")
    print()

if __name__ == "__main__":
    demonstrate_basic_decorators()
    demonstrate_decorator_factories()
    demonstrate_class_decorators()
    demonstrate_property_decorators()
    demonstrate_logging_decorator()
    chained_decorators_example()