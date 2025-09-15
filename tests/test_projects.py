"""
项目模块测试
"""

import pytest
import sys
import os
import tempfile
import json

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from projects.calculator import Calculator
from projects.todo_app import Task, TodoApp
from projects.password_generator import PasswordGenerator

class TestCalculator:
    """计算器测试"""
    
    def setup_method(self):
        """每个测试方法前的设置"""
        self.calc = Calculator()
    
    def test_basic_operations(self):
        """测试基本运算"""
        assert self.calc.add(10, 5) == 15
        assert self.calc.subtract(10, 5) == 5
        assert self.calc.multiply(10, 5) == 50
        assert self.calc.divide(10, 5) == 2
    
    def test_advanced_operations(self):
        """测试高级运算"""
        assert self.calc.power(2, 8) == 256
        assert self.calc.sqrt(16) == 4
        assert self.calc.factorial(5) == 120
    
    def test_error_handling(self):
        """测试错误处理"""
        with pytest.raises(ValueError, match="除数不能为零"):
            self.calc.divide(10, 0)
        
        with pytest.raises(ValueError, match="负数不能开平方根"):
            self.calc.sqrt(-4)
        
        with pytest.raises(ValueError, match="负数没有阶乘"):
            self.calc.factorial(-1)
        
        with pytest.raises(ValueError, match="阶乘只能计算整数"):
            self.calc.factorial(3.5)
    
    def test_history(self):
        """测试历史记录"""
        self.calc.add(1, 2)
        self.calc.multiply(3, 4)
        
        history = self.calc.get_history()
        assert len(history) == 2
        assert "1 + 2 = 3" in history[0]
        assert "3 × 4 = 12" in history[1]
        
        self.calc.clear_history()
        assert len(self.calc.get_history()) == 0

class TestTask:
    """任务测试"""
    
    def test_task_creation(self):
        """测试任务创建"""
        task = Task("学习Python", "完成基础教程", "high")
        
        assert task.title == "学习Python"
        assert task.description == "完成基础教程"
        assert task.priority == "high"
        assert task.completed is False
        assert task.completed_at is None
    
    def test_task_completion(self):
        """测试任务完成"""
        task = Task("测试任务")
        
        assert task.completed is False
        
        task.mark_completed()
        assert task.completed is True
        assert task.completed_at is not None
        
        task.mark_pending()
        assert task.completed is False
        assert task.completed_at is None
    
    def test_task_serialization(self):
        """测试任务序列化"""
        task = Task("测试任务", "描述", "medium")
        task.id = 1
        
        # 转换为字典
        task_dict = task.to_dict()
        assert task_dict['title'] == "测试任务"
        assert task_dict['description'] == "描述"
        assert task_dict['priority'] == "medium"
        assert task_dict['id'] == 1
        
        # 从字典创建任务
        new_task = Task.from_dict(task_dict)
        assert new_task.title == task.title
        assert new_task.description == task.description
        assert new_task.priority == task.priority
        assert new_task.id == task.id

class TestTodoApp:
    """待办事项应用测试"""
    
    def setup_method(self):
        """每个测试方法前的设置"""
        # 使用临时文件
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.json')
        self.temp_file.close()
        self.app = TodoApp(self.temp_file.name)
    
    def teardown_method(self):
        """每个测试方法后的清理"""
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
    
    def test_add_task(self):
        """测试添加任务"""
        task = self.app.add_task("测试任务", "描述", "high")
        
        assert task.title == "测试任务"
        assert task.description == "描述"
        assert task.priority == "high"
        assert task.id == 1
        assert len(self.app.tasks) == 1
    
    def test_get_task(self):
        """测试获取任务"""
        task = self.app.add_task("测试任务")
        
        found_task = self.app.get_task(task.id)
        assert found_task is not None
        assert found_task.title == "测试任务"
        
        not_found = self.app.get_task(999)
        assert not_found is None
    
    def test_complete_task(self):
        """测试完成任务"""
        task = self.app.add_task("测试任务")
        
        result = self.app.complete_task(task.id)
        assert result is True
        assert task.completed is True
        
        result = self.app.uncomplete_task(task.id)
        assert result is True
        assert task.completed is False
    
    def test_delete_task(self):
        """测试删除任务"""
        task = self.app.add_task("测试任务")
        initial_count = len(self.app.tasks)
        
        result = self.app.delete_task(task.id)
        assert result is True
        assert len(self.app.tasks) == initial_count - 1
        
        result = self.app.delete_task(999)
        assert result is False
    
    def test_list_tasks(self):
        """测试列出任务"""
        task1 = self.app.add_task("任务1", priority="high")
        task2 = self.app.add_task("任务2", priority="low")
        task3 = self.app.add_task("任务3", priority="medium")
        
        # 完成一个任务
        self.app.complete_task(task2.id)
        
        # 列出所有任务
        all_tasks = self.app.list_tasks()
        assert len(all_tasks) == 3
        
        # 列出待完成任务
        pending_tasks = self.app.list_tasks(show_completed=False)
        assert len(pending_tasks) == 2
        
        # 按优先级过滤
        high_priority = self.app.list_tasks(filter_priority="high")
        assert len(high_priority) == 1
        assert high_priority[0].priority == "high"
    
    def test_statistics(self):
        """测试统计信息"""
        self.app.add_task("任务1", priority="high")
        self.app.add_task("任务2", priority="medium")
        task3 = self.app.add_task("任务3", priority="low")
        
        # 完成一个任务
        self.app.complete_task(task3.id)
        
        stats = self.app.get_statistics()
        assert stats["total"] == 3
        assert stats["completed"] == 1
        assert stats["pending"] == 2
        assert stats["high_priority"] == 1
        assert stats["medium_priority"] == 1
        assert stats["low_priority"] == 0  # 已完成的不计入
    
    def test_persistence(self):
        """测试数据持久化"""
        # 添加任务
        self.app.add_task("持久化测试")
        
        # 创建新的应用实例，应该能加载之前的数据
        new_app = TodoApp(self.temp_file.name)
        assert len(new_app.tasks) == 1
        assert new_app.tasks[0].title == "持久化测试"

class TestPasswordGenerator:
    """密码生成器测试"""
    
    def setup_method(self):
        """每个测试方法前的设置"""
        self.generator = PasswordGenerator()
    
    def test_generate_simple(self):
        """测试生成简单密码"""
        password = self.generator.generate_simple(8)
        
        assert len(password) == 8
        assert password.isalnum()  # 只包含字母和数字
    
    def test_generate_strong(self):
        """测试生成强密码"""
        password = self.generator.generate_strong(12)
        
        assert len(password) == 12
        
        # 检查是否包含各种字符类型
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.generator.symbols for c in password)
        
        assert has_lower
        assert has_upper
        assert has_digit
        assert has_symbol
    
    def test_generate_strong_no_symbols(self):
        """测试生成不含符号的强密码"""
        password = self.generator.generate_strong(12, include_symbols=False)
        
        assert len(password) == 12
        
        has_symbol = any(c in self.generator.symbols for c in password)
        assert not has_symbol
    
    def test_generate_secure(self):
        """测试生成安全密码"""
        password = self.generator.generate_secure(16)
        
        assert len(password) == 16
        
        # 检查字符类型
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in self.generator.symbols for c in password)
        
        assert has_lower
        assert has_upper
        assert has_digit
        assert has_symbol
    
    def test_generate_memorable(self):
        """测试生成易记密码"""
        password = self.generator.generate_memorable(3, "-")
        
        parts = password.split("-")
        assert len(parts) >= 3  # 至少3个单词部分
        
        # 最后应该有数字
        assert any(c.isdigit() for c in password)
    
    def test_generate_pin(self):
        """测试生成PIN码"""
        pin = self.generator.generate_pin(6)
        
        assert len(pin) == 6
        assert pin.isdigit()
    
    def test_check_strength(self):
        """测试密码强度检查"""
        # 弱密码
        weak_result = self.generator.check_strength("123456")
        assert weak_result["strength"] in ["很弱", "弱"]
        
        # 强密码
        strong_result = self.generator.check_strength("MyStr0ng!P@ssw0rd")
        assert strong_result["strength"] in ["强", "中等"]
        assert strong_result["score"] > weak_result["score"]
    
    def test_password_uniqueness(self):
        """测试密码唯一性"""
        passwords = set()
        
        # 生成100个密码，应该都不相同
        for _ in range(100):
            password = self.generator.generate_strong(12)
            passwords.add(password)
        
        # 由于随机性，应该生成100个不同的密码
        assert len(passwords) == 100

if __name__ == "__main__":
    pytest.main([__file__])