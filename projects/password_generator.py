"""
密码生成器
支持生成各种强度和类型的密码
"""

import random
import string
import secrets
from typing import List, Dict

class PasswordGenerator:
    """密码生成器类"""
    
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.ambiguous = "0O1lI"  # 容易混淆的字符
    
    def generate_simple(self, length: int = 8) -> str:
        """生成简单密码（仅字母数字）"""
        characters = self.lowercase + self.uppercase + self.digits
        return ''.join(random.choices(characters, k=length))
    
    def generate_strong(self, length: int = 12, 
                       include_symbols: bool = True,
                       exclude_ambiguous: bool = True) -> str:
        """生成强密码"""
        characters = self.lowercase + self.uppercase + self.digits
        
        if include_symbols:
            characters += self.symbols
        
        if exclude_ambiguous:
            for char in self.ambiguous:
                characters = characters.replace(char, '')
        
        # 确保密码包含各种类型的字符
        password = []
        
        # 至少包含一个小写字母
        password.append(random.choice(self.lowercase))
        
        # 至少包含一个大写字母
        password.append(random.choice(self.uppercase))
        
        # 至少包含一个数字
        password.append(random.choice(self.digits))
        
        # 如果包含符号，至少包含一个符号
        if include_symbols:
            available_symbols = self.symbols
            if exclude_ambiguous:
                for char in self.ambiguous:
                    available_symbols = available_symbols.replace(char, '')
            password.append(random.choice(available_symbols))
        
        # 填充剩余长度
        remaining_length = length - len(password)
        if remaining_length > 0:
            password.extend(random.choices(characters, k=remaining_length))
        
        # 打乱密码字符顺序
        random.shuffle(password)
        
        return ''.join(password)
    
    def generate_secure(self, length: int = 16) -> str:
        """使用系统安全随机数生成器生成密码"""
        characters = self.lowercase + self.uppercase + self.digits + self.symbols
        
        # 使用secrets模块生成更安全的密码
        password = []
        
        # 确保包含各种字符类型
        password.append(secrets.choice(self.lowercase))
        password.append(secrets.choice(self.uppercase))
        password.append(secrets.choice(self.digits))
        password.append(secrets.choice(self.symbols))
        
        # 填充剩余长度
        for _ in range(length - 4):
            password.append(secrets.choice(characters))
        
        # 打乱顺序
        random.shuffle(password)
        
        return ''.join(password)
    
    def generate_memorable(self, num_words: int = 4, separator: str = "-") -> str:
        """生成易记忆的密码（基于单词）"""
        # 简单的单词列表
        words = [
            "apple", "banana", "cherry", "dragon", "eagle", "forest",
            "guitar", "happy", "island", "jungle", "kitten", "lemon",
            "mountain", "ocean", "piano", "quiet", "rainbow", "sunset",
            "tiger", "umbrella", "violet", "winter", "yellow", "zebra"
        ]
        
        selected_words = random.choices(words, k=num_words)
        
        # 随机大写一些单词
        for i in range(len(selected_words)):
            if random.choice([True, False]):
                selected_words[i] = selected_words[i].capitalize()
        
        # 添加一些数字
        password = separator.join(selected_words)
        password += str(random.randint(10, 99))
        
        return password
    
    def generate_pin(self, length: int = 4) -> str:
        """生成PIN码"""
        return ''.join(random.choices(self.digits, k=length))
    
    def check_strength(self, password: str) -> Dict:
        """检查密码强度"""
        score = 0
        feedback = []
        
        # 长度检查
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        else:
            feedback.append("密码长度至少应为8位")
        
        # 字符类型检查
        has_lower = any(c in self.lowercase for c in password)
        has_upper = any(c in self.uppercase for c in password)
        has_digit = any(c in self.digits for c in password)
        has_symbol = any(c in self.symbols for c in password)
        
        char_types = sum([has_lower, has_upper, has_digit, has_symbol])
        score += char_types
        
        if not has_lower:
            feedback.append("应包含小写字母")
        if not has_upper:
            feedback.append("应包含大写字母")
        if not has_digit:
            feedback.append("应包含数字")
        if not has_symbol:
            feedback.append("应包含特殊符号")
        
        # 重复字符检查
        if len(set(password)) < len(password) * 0.8:
            feedback.append("避免使用重复字符")
            score -= 1
        
        # 常见模式检查
        common_patterns = ["123", "abc", "qwe", "password", "admin"]
        if any(pattern in password.lower() for pattern in common_patterns):
            feedback.append("避免使用常见模式")
            score -= 2
        
        # 评级
        if score >= 6:
            strength = "强"
        elif score >= 4:
            strength = "中等"
        elif score >= 2:
            strength = "弱"
        else:
            strength = "很弱"
        
        return {
            "score": max(0, score),
            "strength": strength,
            "feedback": feedback
        }

def interactive_generator():
    """交互式密码生成器"""
    generator = PasswordGenerator()
    
    print("=== 密码生成器 ===")
    print("选项:")
    print("  1. 简单密码（字母数字）")
    print("  2. 强密码（包含符号）")
    print("  3. 安全密码（系统随机）")
    print("  4. 易记密码（基于单词）")
    print("  5. PIN码")
    print("  6. 检查密码强度")
    print("  7. 批量生成")
    print("  0. 退出")
    print()
    
    while True:
        try:
            choice = input("请选择功能 (0-7): ").strip()
            
            if choice == '0':
                print("再见！")
                break
            
            elif choice == '1':
                length = int(input("密码长度 (默认8): ") or "8")
                password = generator.generate_simple(length)
                print(f"生成的简单密码: {password}")
                
                # 检查强度
                strength = generator.check_strength(password)
                print(f"密码强度: {strength['strength']}")
                print()
            
            elif choice == '2':
                length = int(input("密码长度 (默认12): ") or "12")
                include_symbols = input("包含符号? (y/n, 默认y): ").lower() != 'n'
                exclude_ambiguous = input("排除易混淆字符? (y/n, 默认y): ").lower() != 'n'
                
                password = generator.generate_strong(length, include_symbols, exclude_ambiguous)
                print(f"生成的强密码: {password}")
                
                strength = generator.check_strength(password)
                print(f"密码强度: {strength['strength']}")
                print()
            
            elif choice == '3':
                length = int(input("密码长度 (默认16): ") or "16")
                password = generator.generate_secure(length)
                print(f"生成的安全密码: {password}")
                
                strength = generator.check_strength(password)
                print(f"密码强度: {strength['strength']}")
                print()
            
            elif choice == '4':
                num_words = int(input("单词数量 (默认4): ") or "4")
                separator = input("分隔符 (默认-): ") or "-"
                
                password = generator.generate_memorable(num_words, separator)
                print(f"生成的易记密码: {password}")
                
                strength = generator.check_strength(password)
                print(f"密码强度: {strength['strength']}")
                print()
            
            elif choice == '5':
                length = int(input("PIN码长度 (默认4): ") or "4")
                pin = generator.generate_pin(length)
                print(f"生成的PIN码: {pin}")
                print()
            
            elif choice == '6':
                password = input("请输入要检查的密码: ")
                strength = generator.check_strength(password)
                
                print(f"密码强度: {strength['strength']} (得分: {strength['score']})")
                if strength['feedback']:
                    print("改进建议:")
                    for suggestion in strength['feedback']:
                        print(f"  - {suggestion}")
                print()
            
            elif choice == '7':
                count = int(input("生成数量 (默认5): ") or "5")
                length = int(input("密码长度 (默认12): ") or "12")
                
                print(f"生成 {count} 个强密码:")
                for i in range(count):
                    password = generator.generate_strong(length)
                    print(f"  {i+1:2d}. {password}")
                print()
            
            else:
                print("无效选择，请重试")
        
        except ValueError:
            print("请输入有效的数字")
        except KeyboardInterrupt:
            print("\n程序被用户中断")
            break
        except Exception as e:
            print(f"发生错误: {e}")

def demo_generator():
    """演示密码生成器功能"""
    print("=== 密码生成器演示 ===\n")
    
    generator = PasswordGenerator()
    
    print("1. 不同类型的密码:")
    print(f"  简单密码: {generator.generate_simple(8)}")
    print(f"  强密码: {generator.generate_strong(12)}")
    print(f"  安全密码: {generator.generate_secure(16)}")
    print(f"  易记密码: {generator.generate_memorable(3)}")
    print(f"  PIN码: {generator.generate_pin(6)}")
    print()
    
    print("2. 批量生成强密码:")
    for i in range(5):
        password = generator.generate_strong(10)
        print(f"  {password}")
    print()
    
    print("3. 密码强度检查:")
    test_passwords = [
        "123456",
        "password",
        "Abc123",
        "MyP@ssw0rd!",
        "Tr0ub4dor&3"
    ]
    
    for pwd in test_passwords:
        strength = generator.check_strength(pwd)
        print(f"  '{pwd}' - 强度: {strength['strength']} (得分: {strength['score']})")
        if strength['feedback']:
            print(f"    建议: {', '.join(strength['feedback'])}")
    print()
    
    print("4. 自定义参数:")
    print(f"  20位强密码: {generator.generate_strong(20)}")
    print(f"  无符号密码: {generator.generate_strong(12, include_symbols=False)}")
    print(f"  包含易混淆字符: {generator.generate_strong(12, exclude_ambiguous=False)}")
    print()

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_generator()
    else:
        try:
            interactive_generator()
        except KeyboardInterrupt:
            print("\n程序被用户中断")
        except EOFError:
            print("\n程序结束")