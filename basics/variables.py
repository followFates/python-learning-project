"""
Python变量基础
学习Python中的变量定义、命名规则和作用域
"""

def demonstrate_variables():
    """演示变量的基本使用"""
    print("=== Python变量基础 ===\n")
    
    # 1. 变量定义和赋值
    print("1. 变量定义和赋值:")
    name = "张三"
    age = 25
    height = 175.5
    is_student = True
    
    print(f"姓名: {name}")
    print(f"年龄: {age}")
    print(f"身高: {height}cm")
    print(f"是否为学生: {is_student}")
    print()
    
    # 2. 变量类型
    print("2. 变量类型:")
    print(f"name的类型: {type(name)}")
    print(f"age的类型: {type(age)}")
    print(f"height的类型: {type(height)}")
    print(f"is_student的类型: {type(is_student)}")
    print()
    
    # 3. 多重赋值
    print("3. 多重赋值:")
    x, y, z = 1, 2, 3
    print(f"x={x}, y={y}, z={z}")
    
    a = b = c = 10
    print(f"a={a}, b={b}, c={c}")
    print()
    
    # 4. 变量交换
    print("4. 变量交换:")
    print(f"交换前: x={x}, y={y}")
    x, y = y, x
    print(f"交换后: x={x}, y={y}")
    print()
    
    # 5. 全局变量和局部变量
    print("5. 全局变量和局部变量:")
    global_var = "我是全局变量"
    
    def local_function():
        local_var = "我是局部变量"
        print(f"函数内部: {global_var}")
        print(f"函数内部: {local_var}")
    
    local_function()
    print(f"函数外部: {global_var}")
    # print(local_var)  # 这会报错，因为local_var在函数外部不可见
    print()

def variable_naming_rules():
    """演示变量命名规则"""
    print("=== 变量命名规则 ===\n")
    
    # 正确的变量名
    user_name = "正确命名"
    userName = "驼峰命名"
    _private_var = "私有变量"
    var123 = "包含数字"
    
    print("正确的变量命名:")
    print(f"user_name: {user_name}")
    print(f"userName: {userName}")
    print(f"_private_var: {_private_var}")
    print(f"var123: {var123}")
    print()
    
    # 错误的变量名示例（注释掉，因为会报错）
    print("错误的变量命名示例（不能运行）:")
    print("# 123var = '不能以数字开头'")
    print("# user-name = '不能包含连字符'")
    print("# class = '不能使用关键字'")
    print()

def constants_example():
    """演示常量的使用"""
    print("=== 常量示例 ===\n")
    
    # Python中没有真正的常量，但约定使用大写字母
    PI = 3.14159
    MAX_SIZE = 100
    DEFAULT_COLOR = "blue"
    
    print(f"圆周率: {PI}")
    print(f"最大尺寸: {MAX_SIZE}")
    print(f"默认颜色: {DEFAULT_COLOR}")
    print()

if __name__ == "__main__":
    demonstrate_variables()
    variable_naming_rules()
    constants_example()