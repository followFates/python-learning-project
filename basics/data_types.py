"""
Python数据类型详解
包括数字、字符串、布尔值、列表、元组、字典、集合等
"""

def numeric_types():
    """数字类型演示"""
    print("=== 数字类型 ===\n")
    
    # 整数
    integer_num = 42
    negative_num = -17
    binary_num = 0b1010  # 二进制
    octal_num = 0o12     # 八进制
    hex_num = 0xFF       # 十六进制
    
    print("整数类型:")
    print(f"十进制: {integer_num}")
    print(f"负数: {negative_num}")
    print(f"二进制 0b1010: {binary_num}")
    print(f"八进制 0o12: {octal_num}")
    print(f"十六进制 0xFF: {hex_num}")
    print()
    
    # 浮点数
    float_num = 3.14
    scientific_num = 1.5e2  # 科学计数法
    
    print("浮点数类型:")
    print(f"小数: {float_num}")
    print(f"科学计数法 1.5e2: {scientific_num}")
    print()
    
    # 复数
    complex_num = 3 + 4j
    print(f"复数: {complex_num}")
    print(f"实部: {complex_num.real}")
    print(f"虚部: {complex_num.imag}")
    print()

def string_types():
    """字符串类型演示"""
    print("=== 字符串类型 ===\n")
    
    # 字符串定义
    single_quote = '单引号字符串'
    double_quote = "双引号字符串"
    triple_quote = """三引号字符串
    可以跨行"""
    
    print("字符串定义:")
    print(f"单引号: {single_quote}")
    print(f"双引号: {double_quote}")
    print(f"三引号: {triple_quote}")
    print()
    
    # 字符串操作
    name = "Python"
    version = "3.12"
    
    print("字符串操作:")
    print(f"连接: {name + ' ' + version}")
    print(f"重复: {name * 3}")
    print(f"长度: {len(name)}")
    print(f"大写: {name.upper()}")
    print(f"小写: {name.lower()}")
    print(f"首字母大写: {name.capitalize()}")
    print()
    
    # 字符串格式化
    age = 25
    print("字符串格式化:")
    print(f"f-string: 我今年{age}岁")
    print("format方法: 我今年{}岁".format(age))
    print("百分号格式化: 我今年%d岁" % age)
    print()

def boolean_types():
    """布尔类型演示"""
    print("=== 布尔类型 ===\n")
    
    is_true = True
    is_false = False
    
    print(f"True: {is_true}")
    print(f"False: {is_false}")
    print()
    
    # 布尔运算
    print("布尔运算:")
    print(f"True and False: {True and False}")
    print(f"True or False: {True or False}")
    print(f"not True: {not True}")
    print()
    
    # 真值测试
    print("真值测试:")
    print(f"bool(1): {bool(1)}")
    print(f"bool(0): {bool(0)}")
    print(f"bool(''): {bool('')}")
    print(f"bool('hello'): {bool('hello')}")
    print(f"bool([]): {bool([])}")
    print(f"bool([1, 2, 3]): {bool([1, 2, 3])}")
    print()

def list_types():
    """列表类型演示"""
    print("=== 列表类型 ===\n")
    
    # 列表创建
    numbers = [1, 2, 3, 4, 5]
    mixed_list = [1, "hello", 3.14, True]
    nested_list = [[1, 2], [3, 4], [5, 6]]
    
    print("列表创建:")
    print(f"数字列表: {numbers}")
    print(f"混合列表: {mixed_list}")
    print(f"嵌套列表: {nested_list}")
    print()
    
    # 列表操作
    fruits = ["苹果", "香蕉", "橙子"]
    print("列表操作:")
    print(f"原列表: {fruits}")
    
    fruits.append("葡萄")
    print(f"添加元素: {fruits}")
    
    fruits.insert(1, "草莓")
    print(f"插入元素: {fruits}")
    
    fruits.remove("香蕉")
    print(f"删除元素: {fruits}")
    
    print(f"列表长度: {len(fruits)}")
    print(f"第一个元素: {fruits[0]}")
    print(f"最后一个元素: {fruits[-1]}")
    print(f"切片 [1:3]: {fruits[1:3]}")
    print()

def tuple_types():
    """元组类型演示"""
    print("=== 元组类型 ===\n")
    
    # 元组创建
    coordinates = (10, 20)
    colors = ("红", "绿", "蓝")
    single_tuple = (42,)  # 单元素元组需要逗号
    
    print("元组创建:")
    print(f"坐标: {coordinates}")
    print(f"颜色: {colors}")
    print(f"单元素元组: {single_tuple}")
    print()
    
    # 元组操作
    print("元组操作:")
    print(f"长度: {len(colors)}")
    print(f"第一个元素: {colors[0]}")
    print(f"元组连接: {coordinates + (30, 40)}")
    
    # 元组解包
    x, y = coordinates
    print(f"解包: x={x}, y={y}")
    print()

def dict_types():
    """字典类型演示"""
    print("=== 字典类型 ===\n")
    
    # 字典创建
    student = {
        "name": "张三",
        "age": 20,
        "grade": "大二",
        "subjects": ["数学", "物理", "化学"]
    }
    
    print("字典创建:")
    print(f"学生信息: {student}")
    print()
    
    # 字典操作
    print("字典操作:")
    print(f"姓名: {student['name']}")
    print(f"年龄: {student.get('age', '未知')}")
    
    student["city"] = "北京"
    print(f"添加键值对: {student}")
    
    del student["grade"]
    print(f"删除键值对: {student}")
    
    print(f"所有键: {list(student.keys())}")
    print(f"所有值: {list(student.values())}")
    print(f"所有项: {list(student.items())}")
    print()

def set_types():
    """集合类型演示"""
    print("=== 集合类型 ===\n")
    
    # 集合创建
    numbers = {1, 2, 3, 4, 5}
    fruits = {"苹果", "香蕉", "橙子", "苹果"}  # 重复元素会被去除
    
    print("集合创建:")
    print(f"数字集合: {numbers}")
    print(f"水果集合: {fruits}")  # 注意重复的"苹果"只保留一个
    print()
    
    # 集合操作
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    
    print("集合操作:")
    print(f"集合1: {set1}")
    print(f"集合2: {set2}")
    print(f"并集: {set1 | set2}")
    print(f"交集: {set1 & set2}")
    print(f"差集: {set1 - set2}")
    print(f"对称差集: {set1 ^ set2}")
    print()

def type_conversion():
    """类型转换演示"""
    print("=== 类型转换 ===\n")
    
    # 数字转换
    print("数字转换:")
    print(f"int('123'): {int('123')}")
    print(f"float('3.14'): {float('3.14')}")
    print(f"str(42): '{str(42)}'")
    print()
    
    # 容器转换
    print("容器转换:")
    numbers = [1, 2, 3, 4, 5]
    print(f"列表: {numbers}")
    print(f"转元组: {tuple(numbers)}")
    print(f"转集合: {set(numbers)}")
    
    text = "hello"
    print(f"字符串: '{text}'")
    print(f"转列表: {list(text)}")
    print()

if __name__ == "__main__":
    numeric_types()
    string_types()
    boolean_types()
    list_types()
    tuple_types()
    dict_types()
    set_types()
    type_conversion()