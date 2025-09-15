"""
简单计算器项目
支持基本的四则运算和一些高级功能
"""

import math

class Calculator:
    """计算器类"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """加法"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """减法"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """乘法"""
        result = a * b
        self.history.append(f"{a} × {b} = {result}")
        return result
    
    def divide(self, a, b):
        """除法"""
        if b == 0:
            raise ValueError("除数不能为零")
        result = a / b
        self.history.append(f"{a} ÷ {b} = {result}")
        return result
    
    def power(self, a, b):
        """幂运算"""
        result = a ** b
        self.history.append(f"{a} ^ {b} = {result}")
        return result
    
    def sqrt(self, a):
        """平方根"""
        if a < 0:
            raise ValueError("负数不能开平方根")
        result = math.sqrt(a)
        self.history.append(f"√{a} = {result}")
        return result
    
    def factorial(self, n):
        """阶乘"""
        if n < 0:
            raise ValueError("负数没有阶乘")
        if not isinstance(n, int):
            raise ValueError("阶乘只能计算整数")
        
        result = math.factorial(n)
        self.history.append(f"{n}! = {result}")
        return result
    
    def get_history(self):
        """获取计算历史"""
        return self.history.copy()
    
    def clear_history(self):
        """清空历史记录"""
        self.history.clear()

def parse_expression(expression):
    """解析简单的数学表达式"""
    expression = expression.replace(" ", "")
    
    # 支持的运算符
    operators = ['+', '-', '*', '/', '^']
    
    for op in operators:
        if op in expression:
            parts = expression.split(op)
            if len(parts) == 2:
                try:
                    a = float(parts[0])
                    b = float(parts[1])
                    return a, op, b
                except ValueError:
                    return None
    
    return None

def interactive_calculator():
    """交互式计算器"""
    calc = Calculator()
    
    print("=== Python计算器 ===")
    print("支持的操作:")
    print("  基本运算: +, -, *, /")
    print("  高级运算: ^ (幂), sqrt(数字), !(阶乘)")
    print("  特殊命令: history (历史), clear (清空), quit (退出)")
    print("示例: 5 + 3, sqrt(16), 5!")
    print()
    
    while True:
        try:
            user_input = input("请输入计算表达式: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("再见！")
                break
            
            if user_input.lower() == 'history':
                history = calc.get_history()
                if history:
                    print("计算历史:")
                    for record in history[-10:]:  # 显示最近10条
                        print(f"  {record}")
                else:
                    print("暂无计算历史")
                continue
            
            if user_input.lower() == 'clear':
                calc.clear_history()
                print("历史记录已清空")
                continue
            
            # 处理特殊函数
            if user_input.startswith('sqrt(') and user_input.endswith(')'):
                num_str = user_input[5:-1]
                num = float(num_str)
                result = calc.sqrt(num)
                print(f"结果: {result}")
                continue
            
            if user_input.endswith('!'):
                num_str = user_input[:-1]
                num = int(float(num_str))
                result = calc.factorial(num)
                print(f"结果: {result}")
                continue
            
            # 解析普通表达式
            parsed = parse_expression(user_input)
            if parsed:
                a, op, b = parsed
                
                if op == '+':
                    result = calc.add(a, b)
                elif op == '-':
                    result = calc.subtract(a, b)
                elif op == '*':
                    result = calc.multiply(a, b)
                elif op == '/':
                    result = calc.divide(a, b)
                elif op == '^':
                    result = calc.power(a, b)
                
                print(f"结果: {result}")
            else:
                print("无法解析表达式，请检查格式")
        
        except ValueError as e:
            print(f"错误: {e}")
        except Exception as e:
            print(f"发生错误: {e}")

def demo_calculator():
    """演示计算器功能"""
    print("=== 计算器演示 ===\n")
    
    calc = Calculator()
    
    # 基本运算演示
    print("1. 基本运算:")
    print(f"  10 + 5 = {calc.add(10, 5)}")
    print(f"  10 - 5 = {calc.subtract(10, 5)}")
    print(f"  10 × 5 = {calc.multiply(10, 5)}")
    print(f"  10 ÷ 5 = {calc.divide(10, 5)}")
    print()
    
    # 高级运算演示
    print("2. 高级运算:")
    print(f"  2 ^ 8 = {calc.power(2, 8)}")
    print(f"  √16 = {calc.sqrt(16)}")
    print(f"  5! = {calc.factorial(5)}")
    print()
    
    # 错误处理演示
    print("3. 错误处理:")
    try:
        calc.divide(10, 0)
    except ValueError as e:
        print(f"  除零错误: {e}")
    
    try:
        calc.sqrt(-4)
    except ValueError as e:
        print(f"  负数开方错误: {e}")
    
    try:
        calc.factorial(-1)
    except ValueError as e:
        print(f"  负数阶乘错误: {e}")
    print()
    
    # 历史记录演示
    print("4. 计算历史:")
    history = calc.get_history()
    for record in history:
        print(f"  {record}")
    print()

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_calculator()
    else:
        try:
            interactive_calculator()
        except KeyboardInterrupt:
            print("\n程序被用户中断")
        except EOFError:
            print("\n程序结束")