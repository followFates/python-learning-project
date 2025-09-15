"""
待办事项管理应用
支持添加、删除、标记完成、查看任务等功能
"""

import json
import os
from datetime import datetime, date
from typing import List, Dict, Optional

class Task:
    """任务类"""
    
    def __init__(self, title: str, description: str = "", priority: str = "medium"):
        self.id = None
        self.title = title
        self.description = description
        self.priority = priority  # low, medium, high
        self.completed = False
        self.created_at = datetime.now()
        self.completed_at = None
    
    def mark_completed(self):
        """标记任务为已完成"""
        self.completed = True
        self.completed_at = datetime.now()
    
    def mark_pending(self):
        """标记任务为待完成"""
        self.completed = False
        self.completed_at = None
    
    def to_dict(self) -> Dict:
        """转换为字典"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'completed': self.completed,
            'created_at': self.created_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        """从字典创建任务"""
        task = cls(data['title'], data['description'], data['priority'])
        task.id = data['id']
        task.completed = data['completed']
        task.created_at = datetime.fromisoformat(data['created_at'])
        if data['completed_at']:
            task.completed_at = datetime.fromisoformat(data['completed_at'])
        return task
    
    def __str__(self) -> str:
        status = "✓" if self.completed else "○"
        priority_symbols = {"low": "↓", "medium": "→", "high": "↑"}
        priority_symbol = priority_symbols.get(self.priority, "→")
        
        return f"[{status}] {priority_symbol} {self.title}"

class TodoApp:
    """待办事项应用"""
    
    def __init__(self, data_file: str = "todos.json"):
        self.data_file = data_file
        self.tasks: List[Task] = []
        self.next_id = 1
        self.load_tasks()
    
    def load_tasks(self):
        """从文件加载任务"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task_data) for task_data in data['tasks']]
                    self.next_id = data.get('next_id', 1)
            except (json.JSONDecodeError, KeyError, FileNotFoundError):
                self.tasks = []
                self.next_id = 1
    
    def save_tasks(self):
        """保存任务到文件"""
        data = {
            'tasks': [task.to_dict() for task in self.tasks],
            'next_id': self.next_id
        }
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def add_task(self, title: str, description: str = "", priority: str = "medium") -> Task:
        """添加新任务"""
        task = Task(title, description, priority)
        task.id = self.next_id
        self.next_id += 1
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """根据ID获取任务"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def delete_task(self, task_id: int) -> bool:
        """删除任务"""
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            return True
        return False
    
    def complete_task(self, task_id: int) -> bool:
        """完成任务"""
        task = self.get_task(task_id)
        if task:
            task.mark_completed()
            self.save_tasks()
            return True
        return False
    
    def uncomplete_task(self, task_id: int) -> bool:
        """取消完成任务"""
        task = self.get_task(task_id)
        if task:
            task.mark_pending()
            self.save_tasks()
            return True
        return False
    
    def list_tasks(self, show_completed: bool = True, filter_priority: str = None) -> List[Task]:
        """列出任务"""
        filtered_tasks = self.tasks
        
        if not show_completed:
            filtered_tasks = [task for task in filtered_tasks if not task.completed]
        
        if filter_priority:
            filtered_tasks = [task for task in filtered_tasks if task.priority == filter_priority]
        
        # 按优先级和创建时间排序
        priority_order = {"high": 0, "medium": 1, "low": 2}
        filtered_tasks.sort(key=lambda t: (t.completed, priority_order.get(t.priority, 1), t.created_at))
        
        return filtered_tasks
    
    def get_statistics(self) -> Dict:
        """获取统计信息"""
        total = len(self.tasks)
        completed = len([task for task in self.tasks if task.completed])
        pending = total - completed
        
        priority_stats = {"high": 0, "medium": 0, "low": 0}
        for task in self.tasks:
            if not task.completed:
                priority_stats[task.priority] += 1
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "high_priority": priority_stats["high"],
            "medium_priority": priority_stats["medium"],
            "low_priority": priority_stats["low"]
        }

def print_tasks(tasks: List[Task]):
    """打印任务列表"""
    if not tasks:
        print("  没有任务")
        return
    
    for task in tasks:
        print(f"  {task.id:2d}. {task}")
        if task.description:
            print(f"      描述: {task.description}")
        
        created_date = task.created_at.strftime("%Y-%m-%d %H:%M")
        print(f"      创建时间: {created_date}")
        
        if task.completed and task.completed_at:
            completed_date = task.completed_at.strftime("%Y-%m-%d %H:%M")
            print(f"      完成时间: {completed_date}")
        print()

def interactive_todo():
    """交互式待办事项应用"""
    app = TodoApp()
    
    print("=== 待办事项管理器 ===")
    print("命令:")
    print("  add <标题> [描述] [优先级]  - 添加任务")
    print("  list [all|pending]          - 列出任务")
    print("  complete <ID>               - 完成任务")
    print("  uncomplete <ID>             - 取消完成")
    print("  delete <ID>                 - 删除任务")
    print("  stats                       - 显示统计")
    print("  quit                        - 退出")
    print()
    
    while True:
        try:
            command = input("请输入命令: ").strip().split()
            
            if not command:
                continue
            
            cmd = command[0].lower()
            
            if cmd in ['quit', 'exit', 'q']:
                print("再见！")
                break
            
            elif cmd == 'add':
                if len(command) < 2:
                    print("请提供任务标题")
                    continue
                
                title = command[1]
                description = command[2] if len(command) > 2 else ""
                priority = command[3] if len(command) > 3 and command[3] in ['low', 'medium', 'high'] else "medium"
                
                task = app.add_task(title, description, priority)
                print(f"已添加任务: {task}")
            
            elif cmd == 'list':
                show_type = command[1] if len(command) > 1 else "all"
                show_completed = show_type != "pending"
                
                tasks = app.list_tasks(show_completed=show_completed)
                print(f"\n任务列表 ({'全部' if show_completed else '待完成'}):")
                print_tasks(tasks)
            
            elif cmd == 'complete':
                if len(command) < 2:
                    print("请提供任务ID")
                    continue
                
                try:
                    task_id = int(command[1])
                    if app.complete_task(task_id):
                        print(f"任务 {task_id} 已完成")
                    else:
                        print(f"未找到任务 {task_id}")
                except ValueError:
                    print("任务ID必须是数字")
            
            elif cmd == 'uncomplete':
                if len(command) < 2:
                    print("请提供任务ID")
                    continue
                
                try:
                    task_id = int(command[1])
                    if app.uncomplete_task(task_id):
                        print(f"任务 {task_id} 已标记为待完成")
                    else:
                        print(f"未找到任务 {task_id}")
                except ValueError:
                    print("任务ID必须是数字")
            
            elif cmd == 'delete':
                if len(command) < 2:
                    print("请提供任务ID")
                    continue
                
                try:
                    task_id = int(command[1])
                    if app.delete_task(task_id):
                        print(f"任务 {task_id} 已删除")
                    else:
                        print(f"未找到任务 {task_id}")
                except ValueError:
                    print("任务ID必须是数字")
            
            elif cmd == 'stats':
                stats = app.get_statistics()
                print("\n统计信息:")
                print(f"  总任务数: {stats['total']}")
                print(f"  已完成: {stats['completed']}")
                print(f"  待完成: {stats['pending']}")
                print(f"  高优先级: {stats['high_priority']}")
                print(f"  中优先级: {stats['medium_priority']}")
                print(f"  低优先级: {stats['low_priority']}")
                
                if stats['total'] > 0:
                    completion_rate = (stats['completed'] / stats['total']) * 100
                    print(f"  完成率: {completion_rate:.1f}%")
                print()
            
            else:
                print("未知命令，请重试")
        
        except KeyboardInterrupt:
            print("\n程序被用户中断")
            break
        except Exception as e:
            print(f"发生错误: {e}")

def demo_todo():
    """演示待办事项功能"""
    print("=== 待办事项应用演示 ===\n")
    
    # 使用临时文件避免影响用户数据
    app = TodoApp("demo_todos.json")
    
    # 清空现有数据
    app.tasks = []
    app.next_id = 1
    
    print("1. 添加任务:")
    task1 = app.add_task("学习Python", "完成Python基础教程", "high")
    task2 = app.add_task("买菜", "去超市买蔬菜和水果", "medium")
    task3 = app.add_task("锻炼", "跑步30分钟", "low")
    
    print(f"  {task1}")
    print(f"  {task2}")
    print(f"  {task3}")
    print()
    
    print("2. 任务列表:")
    tasks = app.list_tasks()
    print_tasks(tasks)
    
    print("3. 完成任务:")
    app.complete_task(2)
    print("  已完成任务: 买菜")
    print()
    
    print("4. 待完成任务:")
    pending_tasks = app.list_tasks(show_completed=False)
    print_tasks(pending_tasks)
    
    print("5. 统计信息:")
    stats = app.get_statistics()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    print()
    
    # 清理演示文件
    if os.path.exists("demo_todos.json"):
        os.remove("demo_todos.json")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_todo()
    else:
        try:
            interactive_todo()
        except KeyboardInterrupt:
            print("\n程序被用户中断")
        except EOFError:
            print("\n程序结束")