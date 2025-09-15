"""
Flask Web应用示例
包括路由、模板、表单处理、API等功能
"""

from flask import Flask, render_template_string, request, jsonify, redirect, url_for, session
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # 在生产环境中应该使用更安全的密钥

# 简单的内存数据存储
tasks = []
users = {"admin": "password123"}  # 简单的用户存储

# HTML模板
HOME_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Python学习项目 - Flask应用</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .container { max-width: 800px; margin: 0 auto; }
        .nav { background: #f0f0f0; padding: 10px; margin-bottom: 20px; }
        .nav a { margin-right: 15px; text-decoration: none; color: #333; }
        .nav a:hover { color: #007bff; }
        .task { border: 1px solid #ddd; padding: 10px; margin: 10px 0; border-radius: 5px; }
        .task.completed { background-color: #f0f8f0; }
        .form-group { margin: 10px 0; }
        .form-group label { display: block; margin-bottom: 5px; }
        .form-group input, .form-group textarea, .form-group select { 
            width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 3px; 
        }
        .btn { padding: 8px 16px; background: #007bff; color: white; border: none; border-radius: 3px; cursor: pointer; }
        .btn:hover { background: #0056b3; }
        .btn-danger { background: #dc3545; }
        .btn-danger:hover { background: #c82333; }
        .alert { padding: 10px; margin: 10px 0; border-radius: 3px; }
        .alert-success { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .alert-error { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
    </style>
</head>
<body>
    <div class="container">
        <div class="nav">
            <a href="/">首页</a>
            <a href="/tasks">任务管理</a>
            <a href="/api/tasks">API文档</a>
            {% if 'user' in session %}
                <a href="/logout">退出 ({{ session['user'] }})</a>
            {% else %}
                <a href="/login">登录</a>
            {% endif %}
        </div>
        
        <h1>Python学习项目 - Flask Web应用</h1>
        
        <h2>功能特性</h2>
        <ul>
            <li><strong>任务管理</strong> - 添加、查看、完成、删除任务</li>
            <li><strong>用户认证</strong> - 简单的登录/退出功能</li>
            <li><strong>RESTful API</strong> - JSON API接口</li>
            <li><strong>响应式设计</strong> - 简洁的用户界面</li>
        </ul>
        
        <h2>API端点</h2>
        <ul>
            <li><code>GET /api/tasks</code> - 获取所有任务</li>
            <li><code>POST /api/tasks</code> - 创建新任务</li>
            <li><code>PUT /api/tasks/&lt;id&gt;</code> - 更新任务</li>
            <li><code>DELETE /api/tasks/&lt;id&gt;</code> - 删除任务</li>
        </ul>
        
        <h2>使用说明</h2>
        <ol>
            <li>点击"任务管理"开始使用任务功能</li>
            <li>使用用户名"admin"，密码"password123"登录</li>
            <li>尝试API端点进行程序化访问</li>
        </ol>
        
        <p><strong>当前时间:</strong> {{ current_time }}</p>
        <p><strong>任务总数:</strong> {{ task_count }}</p>
    </div>
</body>
</html>
"""

TASKS_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>任务管理</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .container { max-width: 800px; margin: 0 auto; }
        .nav { background: #f0f0f0; padding: 10px; margin-bottom: 20px; }
        .nav a { margin-right: 15px; text-decoration: none; color: #333; }
        .nav a:hover { color: #007bff; }
        .task { border: 1px solid #ddd; padding: 10px; margin: 10px 0; border-radius: 5px; }
        .task.completed { background-color: #f0f8f0; }
        .form-group { margin: 10px 0; }
        .form-group label { display: block; margin-bottom: 5px; }
        .form-group input, .form-group textarea, .form-group select { 
            width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 3px; 
        }
        .btn { padding: 8px 16px; background: #007bff; color: white; border: none; border-radius: 3px; cursor: pointer; }
        .btn:hover { background: #0056b3; }
        .btn-danger { background: #dc3545; }
        .btn-danger:hover { background: #c82333; }
        .alert { padding: 10px; margin: 10px 0; border-radius: 3px; }
        .alert-success { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .alert-error { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
    </style>
</head>
<body>
    <div class="container">
        <div class="nav">
            <a href="/">首页</a>
            <a href="/tasks">任务管理</a>
            <a href="/api/tasks">API文档</a>
            {% if 'user' in session %}
                <a href="/logout">退出 ({{ session['user'] }})</a>
            {% else %}
                <a href="/login">登录</a>
            {% endif %}
        </div>
        
        <h1>任务管理</h1>
        
        {% if message %}
            <div class="alert alert-success">{{ message }}</div>
        {% endif %}
        
        {% if error %}
            <div class="alert alert-error">{{ error }}</div>
        {% endif %}
        
        <h2>添加新任务</h2>
        <form method="POST" action="/tasks">
            <div class="form-group">
                <label for="title">任务标题:</label>
                <input type="text" id="title" name="title" required>
            </div>
            <div class="form-group">
                <label for="description">任务描述:</label>
                <textarea id="description" name="description" rows="3"></textarea>
            </div>
            <div class="form-group">
                <label for="priority">优先级:</label>
                <select id="priority" name="priority">
                    <option value="low">低</option>
                    <option value="medium" selected>中</option>
                    <option value="high">高</option>
                </select>
            </div>
            <button type="submit" class="btn">添加任务</button>
        </form>
        
        <h2>任务列表</h2>
        {% if tasks %}
            {% for task in tasks %}
                <div class="task {% if task.completed %}completed{% endif %}">
                    <h3>{{ task.title }} 
                        <span style="color: {% if task.priority == 'high' %}red{% elif task.priority == 'medium' %}orange{% else %}green{% endif %}">
                            ({{ task.priority }})
                        </span>
                    </h3>
                    {% if task.description %}
                        <p>{{ task.description }}</p>
                    {% endif %}
                    <p><small>创建时间: {{ task.created_at }}</small></p>
                    {% if task.completed %}
                        <p><small>完成时间: {{ task.completed_at }}</small></p>
                        <form method="POST" action="/tasks/{{ task.id }}/uncomplete" style="display: inline;">
                            <button type="submit" class="btn">标记为未完成</button>
                        </form>
                    {% else %}
                        <form method="POST" action="/tasks/{{ task.id }}/complete" style="display: inline;">
                            <button type="submit" class="btn">标记为完成</button>
                        </form>
                    {% endif %}
                    <form method="POST" action="/tasks/{{ task.id }}/delete" style="display: inline;">
                        <button type="submit" class="btn btn-danger" onclick="return confirm('确定要删除这个任务吗？')">删除</button>
                    </form>
                </div>
            {% endfor %}
        {% else %}
            <p>暂无任务。</p>
        {% endif %}
    </div>
</body>
</html>
"""

LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>登录</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        .container { max-width: 400px; margin: 0 auto; }
        .form-group { margin: 10px 0; }
        .form-group label { display: block; margin-bottom: 5px; }
        .form-group input { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 3px; }
        .btn { padding: 8px 16px; background: #007bff; color: white; border: none; border-radius: 3px; cursor: pointer; }
        .btn:hover { background: #0056b3; }
        .alert { padding: 10px; margin: 10px 0; border-radius: 3px; }
        .alert-error { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
    </style>
</head>
<body>
    <div class="container">
        <h1>登录</h1>
        
        {% if error %}
            <div class="alert alert-error">{{ error }}</div>
        {% endif %}
        
        <form method="POST">
            <div class="form-group">
                <label for="username">用户名:</label>
                <input type="text" id="username" name="username" required>
            </div>
            <div class="form-group">
                <label for="password">密码:</label>
                <input type="password" id="password" name="password" required>
            </div>
            <button type="submit" class="btn">登录</button>
        </form>
        
        <p><a href="/">返回首页</a></p>
        
        <div style="margin-top: 20px; padding: 10px; background: #f8f9fa; border-radius: 3px;">
            <strong>测试账号:</strong><br>
            用户名: admin<br>
            密码: password123
        </div>
    </div>
</body>
</html>
"""

class Task:
    """任务类"""
    
    def __init__(self, title, description="", priority="medium"):
        self.id = len(tasks) + 1
        self.title = title
        self.description = description
        self.priority = priority
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.completed_at = None
    
    def complete(self):
        self.completed = True
        self.completed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def uncomplete(self):
        self.completed = False
        self.completed_at = None
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'completed': self.completed,
            'created_at': self.created_at,
            'completed_at': self.completed_at
        }

@app.route('/')
def home():
    """首页"""
    return render_template_string(HOME_TEMPLATE, 
                                current_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                task_count=len(tasks))

@app.route('/tasks', methods=['GET', 'POST'])
def tasks_page():
    """任务页面"""
    message = None
    error = None
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description', '')
        priority = request.form.get('priority', 'medium')
        
        if title:
            task = Task(title, description, priority)
            tasks.append(task)
            message = f"任务 '{title}' 已添加"
        else:
            error = "任务标题不能为空"
    
    return render_template_string(TASKS_TEMPLATE, 
                                tasks=tasks, 
                                message=message, 
                                error=error)

@app.route('/tasks/<int:task_id>/complete', methods=['POST'])
def complete_task(task_id):
    """完成任务"""
    task = next((t for t in tasks if t.id == task_id), None)
    if task:
        task.complete()
    return redirect(url_for('tasks_page'))

@app.route('/tasks/<int:task_id>/uncomplete', methods=['POST'])
def uncomplete_task(task_id):
    """取消完成任务"""
    task = next((t for t in tasks if t.id == task_id), None)
    if task:
        task.uncomplete()
    return redirect(url_for('tasks_page'))

@app.route('/tasks/<int:task_id>/delete', methods=['POST'])
def delete_task(task_id):
    """删除任务"""
    global tasks
    tasks = [t for t in tasks if t.id != task_id]
    return redirect(url_for('tasks_page'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """登录页面"""
    error = None
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in users and users[username] == password:
            session['user'] = username
            return redirect(url_for('home'))
        else:
            error = "用户名或密码错误"
    
    return render_template_string(LOGIN_TEMPLATE, error=error)

@app.route('/logout')
def logout():
    """退出登录"""
    session.pop('user', None)
    return redirect(url_for('home'))

# API路由
@app.route('/api/tasks', methods=['GET'])
def api_get_tasks():
    """获取所有任务的API"""
    return jsonify({
        'tasks': [task.to_dict() for task in tasks],
        'count': len(tasks)
    })

@app.route('/api/tasks', methods=['POST'])
def api_create_task():
    """创建任务的API"""
    data = request.get_json()
    
    if not data or 'title' not in data:
        return jsonify({'error': '缺少任务标题'}), 400
    
    task = Task(
        title=data['title'],
        description=data.get('description', ''),
        priority=data.get('priority', 'medium')
    )
    tasks.append(task)
    
    return jsonify(task.to_dict()), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def api_update_task(task_id):
    """更新任务的API"""
    task = next((t for t in tasks if t.id == task_id), None)
    if not task:
        return jsonify({'error': '任务不存在'}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({'error': '无效的JSON数据'}), 400
    
    # 更新任务属性
    if 'title' in data:
        task.title = data['title']
    if 'description' in data:
        task.description = data['description']
    if 'priority' in data:
        task.priority = data['priority']
    if 'completed' in data:
        if data['completed']:
            task.complete()
        else:
            task.uncomplete()
    
    return jsonify(task.to_dict())

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def api_delete_task(task_id):
    """删除任务的API"""
    global tasks
    task = next((t for t in tasks if t.id == task_id), None)
    if not task:
        return jsonify({'error': '任务不存在'}), 404
    
    tasks = [t for t in tasks if t.id != task_id]
    return jsonify({'message': '任务已删除'})

@app.route('/api/stats')
def api_stats():
    """统计信息API"""
    completed_tasks = [t for t in tasks if t.completed]
    pending_tasks = [t for t in tasks if not t.completed]
    
    priority_stats = {'high': 0, 'medium': 0, 'low': 0}
    for task in pending_tasks:
        priority_stats[task.priority] += 1
    
    return jsonify({
        'total_tasks': len(tasks),
        'completed_tasks': len(completed_tasks),
        'pending_tasks': len(pending_tasks),
        'priority_distribution': priority_stats,
        'completion_rate': len(completed_tasks) / len(tasks) * 100 if tasks else 0
    })

@app.errorhandler(404)
def not_found(error):
    """404错误处理"""
    return jsonify({'error': '页面不存在'}), 404

@app.errorhandler(500)
def internal_error(error):
    """500错误处理"""
    return jsonify({'error': '服务器内部错误'}), 500

def create_sample_data():
    """创建示例数据"""
    if not tasks:  # 只在没有任务时创建示例数据
        sample_tasks = [
            Task("学习Python基础", "完成变量、数据类型、控制流等基础知识", "high"),
            Task("练习编程题", "在LeetCode上完成10道简单题目", "medium"),
            Task("阅读技术文档", "阅读Flask官方文档", "low"),
        ]
        
        # 完成第一个任务作为示例
        sample_tasks[0].complete()
        
        tasks.extend(sample_tasks)

def run_app():
    """运行应用"""
    create_sample_data()
    
    print("=== Flask Web应用启动 ===")
    print("应用功能:")
    print("  - 任务管理系统")
    print("  - 用户认证")
    print("  - RESTful API")
    print("  - 响应式界面")
    print()
    print("访问地址:")
    print("  - 主页: http://localhost:5000/")
    print("  - 任务管理: http://localhost:5000/tasks")
    print("  - API文档: http://localhost:5000/api/tasks")
    print()
    print("测试账号:")
    print("  - 用户名: admin")
    print("  - 密码: password123")
    print()
    print("API测试示例:")
    print("  curl http://localhost:5000/api/tasks")
    print("  curl -X POST -H 'Content-Type: application/json' -d '{\"title\":\"新任务\"}' http://localhost:5000/api/tasks")
    print()
    
    # 在生产环境中，应该使用WSGI服务器如Gunicorn
    app.run(host='0.0.0.0', port=12002, debug=True)

if __name__ == '__main__':
    run_app()