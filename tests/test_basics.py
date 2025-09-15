"""
基础模块测试
"""

import pytest
import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_variables():
    """测试变量基础"""
    # 测试变量赋值
    name = "测试"
    age = 25
    height = 175.5
    is_student = True
    
    assert isinstance(name, str)
    assert isinstance(age, int)
    assert isinstance(height, float)
    assert isinstance(is_student, bool)
    
    # 测试多重赋值
    x, y, z = 1, 2, 3
    assert x == 1
    assert y == 2
    assert z == 3
    
    # 测试变量交换
    x, y = y, x
    assert x == 2
    assert y == 1

def test_data_types():
    """测试数据类型"""
    # 数字类型
    integer_num = 42
    float_num = 3.14
    complex_num = 3 + 4j
    
    assert isinstance(integer_num, int)
    assert isinstance(float_num, float)
    assert isinstance(complex_num, complex)
    assert complex_num.real == 3
    assert complex_num.imag == 4
    
    # 字符串类型
    text = "Hello Python"
    assert len(text) == 12
    assert text.upper() == "HELLO PYTHON"
    assert text.lower() == "hello python"
    
    # 布尔类型
    assert bool(1) is True
    assert bool(0) is False
    assert bool("") is False
    assert bool("hello") is True
    
    # 列表类型
    numbers = [1, 2, 3, 4, 5]
    assert len(numbers) == 5
    assert numbers[0] == 1
    assert numbers[-1] == 5
    assert numbers[1:3] == [2, 3]
    
    # 元组类型
    coordinates = (10, 20)
    assert len(coordinates) == 2
    assert coordinates[0] == 10
    
    # 字典类型
    person = {"name": "张三", "age": 25}
    assert person["name"] == "张三"
    assert person.get("age") == 25
    assert person.get("city", "未知") == "未知"
    
    # 集合类型
    unique_numbers = {1, 2, 3, 3, 4, 4, 5}
    assert len(unique_numbers) == 5  # 重复元素被去除

def test_control_flow():
    """测试控制流"""
    # 条件语句
    def get_grade(score):
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
    
    assert get_grade(95) == "A"
    assert get_grade(85) == "B"
    assert get_grade(75) == "C"
    assert get_grade(65) == "D"
    assert get_grade(55) == "F"
    
    # 循环语句
    def sum_range(n):
        total = 0
        for i in range(n):
            total += i
        return total
    
    assert sum_range(5) == 10  # 0+1+2+3+4
    
    # 列表推导式
    squares = [x**2 for x in range(1, 6)]
    assert squares == [1, 4, 9, 16, 25]
    
    even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
    assert even_squares == [4, 16, 36, 64, 100]

def test_functions():
    """测试函数"""
    # 基本函数
    def add(a, b):
        return a + b
    
    assert add(2, 3) == 5
    
    # 默认参数
    def greet(name, title="先生"):
        return f"Hello, {title} {name}"
    
    assert greet("张三") == "Hello, 先生 张三"
    assert greet("李四", "女士") == "Hello, 女士 李四"
    
    # 可变参数
    def sum_all(*args):
        return sum(args)
    
    assert sum_all(1, 2, 3) == 6
    assert sum_all(1, 2, 3, 4, 5) == 15
    
    # 关键字参数
    def create_person(**kwargs):
        return kwargs
    
    person = create_person(name="张三", age=25, city="北京")
    assert person["name"] == "张三"
    assert person["age"] == 25
    
    # Lambda函数
    square = lambda x: x ** 2
    assert square(5) == 25
    
    # 高阶函数
    numbers = [1, 2, 3, 4, 5]
    squares = list(map(lambda x: x**2, numbers))
    assert squares == [1, 4, 9, 16, 25]
    
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    assert evens == [2, 4]

def test_type_conversion():
    """测试类型转换"""
    # 数字转换
    assert int("123") == 123
    assert float("3.14") == 3.14
    assert str(42) == "42"
    
    # 容器转换
    numbers = [1, 2, 3, 4, 5]
    assert tuple(numbers) == (1, 2, 3, 4, 5)
    assert set(numbers) == {1, 2, 3, 4, 5}
    
    text = "hello"
    assert list(text) == ['h', 'e', 'l', 'l', 'o']

if __name__ == "__main__":
    pytest.main([__file__])