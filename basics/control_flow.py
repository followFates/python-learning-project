"""
Python控制流语句
包括条件语句、循环语句、跳转语句等
"""

def conditional_statements():
    """条件语句演示"""
    print("=== 条件语句 ===\n")
    
    # if语句
    age = 18
    print(f"年龄: {age}")
    
    if age >= 18:
        print("已成年")
    else:
        print("未成年")
    print()
    
    # if-elif-else语句
    score = 85
    print(f"分数: {score}")
    
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    
    print(f"等级: {grade}")
    print()
    
    # 嵌套条件
    weather = "晴天"
    temperature = 25
    
    print(f"天气: {weather}, 温度: {temperature}°C")
    
    if weather == "晴天":
        if temperature > 30:
            print("建议: 穿短袖，带防晒霜")
        elif temperature > 20:
            print("建议: 穿长袖，天气很好")
        else:
            print("建议: 穿外套，有点凉")
    else:
        print("建议: 带雨伞")
    print()

def loop_statements():
    """循环语句演示"""
    print("=== 循环语句 ===\n")
    
    # for循环
    print("1. for循环遍历列表:")
    fruits = ["苹果", "香蕉", "橙子"]
    for fruit in fruits:
        print(f"  {fruit}")
    print()
    
    print("2. for循环使用range:")
    for i in range(5):
        print(f"  数字: {i}")
    print()
    
    print("3. for循环使用range(start, stop, step):")
    for i in range(2, 10, 2):
        print(f"  偶数: {i}")
    print()
    
    # while循环
    print("4. while循环:")
    count = 0
    while count < 5:
        print(f"  计数: {count}")
        count += 1
    print()
    
    # 嵌套循环
    print("5. 嵌套循环 - 乘法表:")
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"{i} × {j} = {i*j}", end="  ")
        print()  # 换行
    print()

def loop_control():
    """循环控制语句演示"""
    print("=== 循环控制语句 ===\n")
    
    # break语句
    print("1. break语句 - 找到第一个偶数:")
    numbers = [1, 3, 5, 8, 9, 10]
    for num in numbers:
        if num % 2 == 0:
            print(f"  找到第一个偶数: {num}")
            break
        print(f"  检查: {num}")
    print()
    
    # continue语句
    print("2. continue语句 - 跳过偶数:")
    for num in range(1, 8):
        if num % 2 == 0:
            continue
        print(f"  奇数: {num}")
    print()
    
    # else子句
    print("3. for-else语句 - 查找质数:")
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                print(f"    {n} 不是质数，因为 {n} % {i} = 0")
                break
        else:
            print(f"    {n} 是质数")
            return True
        return False
    
    test_numbers = [7, 8, 11, 15]
    for num in test_numbers:
        is_prime(num)
    print()

def comprehensions():
    """列表推导式和其他推导式"""
    print("=== 推导式 ===\n")
    
    # 列表推导式
    print("1. 列表推导式:")
    squares = [x**2 for x in range(1, 6)]
    print(f"  平方数: {squares}")
    
    even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
    print(f"  偶数的平方: {even_squares}")
    print()
    
    # 字典推导式
    print("2. 字典推导式:")
    square_dict = {x: x**2 for x in range(1, 6)}
    print(f"  平方字典: {square_dict}")
    print()
    
    # 集合推导式
    print("3. 集合推导式:")
    unique_lengths = {len(word) for word in ["hello", "world", "python", "code"]}
    print(f"  单词长度集合: {unique_lengths}")
    print()
    
    # 生成器表达式
    print("4. 生成器表达式:")
    squares_gen = (x**2 for x in range(1, 6))
    print(f"  生成器对象: {squares_gen}")
    print(f"  生成器内容: {list(squares_gen)}")
    print()

def match_statement():
    """match语句演示（Python 3.10+）"""
    print("=== match语句 ===\n")
    
    def handle_http_status(status):
        match status:
            case 200:
                return "OK"
            case 404:
                return "Not Found"
            case 500:
                return "Internal Server Error"
            case _:  # 默认情况
                return "Unknown Status"
    
    statuses = [200, 404, 500, 403]
    for status in statuses:
        result = handle_http_status(status)
        print(f"  状态码 {status}: {result}")
    print()
    
    # 复杂的match模式
    def analyze_data(data):
        match data:
            case {"type": "user", "name": str(name)}:
                return f"用户: {name}"
            case {"type": "product", "id": int(product_id), "price": float(price)}:
                return f"产品ID: {product_id}, 价格: {price}"
            case [first, *rest] if len(rest) > 0:
                return f"列表，首元素: {first}, 其余: {rest}"
            case _:
                return "未知数据格式"
    
    test_data = [
        {"type": "user", "name": "张三"},
        {"type": "product", "id": 123, "price": 99.9},
        [1, 2, 3, 4],
        "unknown"
    ]
    
    for data in test_data:
        result = analyze_data(data)
        print(f"  数据: {data}")
        print(f"  分析: {result}")
        print()

def practical_examples():
    """实际应用示例"""
    print("=== 实际应用示例 ===\n")
    
    # 示例1: 猜数字游戏
    print("1. 猜数字游戏模拟:")
    import random
    
    target = random.randint(1, 10)
    guesses = [3, 7, 5, target]  # 模拟猜测
    
    for i, guess in enumerate(guesses, 1):
        print(f"  第{i}次猜测: {guess}")
        if guess == target:
            print(f"  恭喜！猜对了，答案是 {target}")
            break
        elif guess < target:
            print("  太小了")
        else:
            print("  太大了")
    print()
    
    # 示例2: 成绩统计
    print("2. 成绩统计:")
    scores = [85, 92, 78, 96, 88, 73, 91]
    
    total = sum(scores)
    average = total / len(scores)
    highest = max(scores)
    lowest = min(scores)
    
    print(f"  总分: {total}")
    print(f"  平均分: {average:.2f}")
    print(f"  最高分: {highest}")
    print(f"  最低分: {lowest}")
    
    # 等级分布
    grade_count = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for score in scores:
        if score >= 90:
            grade_count["A"] += 1
        elif score >= 80:
            grade_count["B"] += 1
        elif score >= 70:
            grade_count["C"] += 1
        elif score >= 60:
            grade_count["D"] += 1
        else:
            grade_count["F"] += 1
    
    print("  等级分布:")
    for grade, count in grade_count.items():
        if count > 0:
            print(f"    {grade}: {count}人")
    print()

if __name__ == "__main__":
    conditional_statements()
    loop_statements()
    loop_control()
    comprehensions()
    try:
        match_statement()
    except SyntaxError:
        print("=== match语句 ===\n")
        print("注意: match语句需要Python 3.10或更高版本\n")
    practical_examples()