"""
Python面向对象编程
包括类定义、继承、多态、封装等概念
"""

class Person:
    """人员基类"""
    
    # 类变量
    species = "Homo sapiens"
    population = 0
    
    def __init__(self, name, age, gender="未知"):
        """初始化方法"""
        self.name = name
        self.age = age
        self.gender = gender
        self._id = None  # 受保护属性
        self.__secret = "这是私有属性"  # 私有属性
        
        # 更新人口计数
        Person.population += 1
    
    def introduce(self):
        """自我介绍"""
        return f"我叫{self.name}，今年{self.age}岁"
    
    def have_birthday(self):
        """过生日，年龄增加1"""
        self.age += 1
        return f"{self.name}过生日了！现在{self.age}岁"
    
    @property
    def id(self):
        """ID属性的getter"""
        return self._id
    
    @id.setter
    def id(self, value):
        """ID属性的setter"""
        if isinstance(value, str) and len(value) > 0:
            self._id = value
        else:
            raise ValueError("ID必须是非空字符串")
    
    @classmethod
    def get_population(cls):
        """类方法：获取人口数量"""
        return cls.population
    
    @staticmethod
    def is_adult(age):
        """静态方法：判断是否成年"""
        return age >= 18
    
    def __str__(self):
        """字符串表示"""
        return f"Person(name='{self.name}', age={self.age})"
    
    def __repr__(self):
        """开发者字符串表示"""
        return f"Person('{self.name}', {self.age}, '{self.gender}')"
    
    def __eq__(self, other):
        """相等比较"""
        if isinstance(other, Person):
            return self.name == other.name and self.age == other.age
        return False

class Student(Person):
    """学生类，继承自Person"""
    
    def __init__(self, name, age, gender, student_id, major):
        super().__init__(name, age, gender)
        self.student_id = student_id
        self.major = major
        self.grades = {}
        self.gpa = 0.0
    
    def add_grade(self, subject, grade):
        """添加成绩"""
        if 0 <= grade <= 100:
            self.grades[subject] = grade
            self._calculate_gpa()
        else:
            raise ValueError("成绩必须在0-100之间")
    
    def _calculate_gpa(self):
        """计算GPA（私有方法）"""
        if self.grades:
            total = sum(self.grades.values())
            self.gpa = total / len(self.grades)
    
    def introduce(self):
        """重写父类方法"""
        base_intro = super().introduce()
        return f"{base_intro}，我是{self.major}专业的学生，学号是{self.student_id}"
    
    def study(self, subject):
        """学习方法"""
        return f"{self.name}正在学习{subject}"
    
    def get_grade_report(self):
        """获取成绩报告"""
        if not self.grades:
            return "暂无成绩记录"
        
        report = f"{self.name}的成绩报告:\n"
        for subject, grade in self.grades.items():
            report += f"  {subject}: {grade}分\n"
        report += f"平均分: {self.gpa:.2f}"
        return report

class Teacher(Person):
    """教师类，继承自Person"""
    
    def __init__(self, name, age, gender, employee_id, department):
        super().__init__(name, age, gender)
        self.employee_id = employee_id
        self.department = department
        self.courses = []
        self.students = []
    
    def add_course(self, course):
        """添加课程"""
        if course not in self.courses:
            self.courses.append(course)
    
    def add_student(self, student):
        """添加学生"""
        if isinstance(student, Student) and student not in self.students:
            self.students.append(student)
    
    def introduce(self):
        """重写父类方法"""
        base_intro = super().introduce()
        return f"{base_intro}，我是{self.department}的老师，工号是{self.employee_id}"
    
    def teach(self, course):
        """教学方法"""
        if course in self.courses:
            return f"{self.name}正在教授{course}"
        else:
            return f"{self.name}不教授{course}课程"
    
    def grade_student(self, student, subject, grade):
        """给学生打分"""
        if student in self.students:
            student.add_grade(subject, grade)
            return f"已给{student.name}的{subject}打分：{grade}"
        else:
            return f"{student.name}不是{self.name}的学生"

class University:
    """大学类，组合模式示例"""
    
    def __init__(self, name):
        self.name = name
        self.students = []
        self.teachers = []
        self.courses = {}
    
    def enroll_student(self, student):
        """招收学生"""
        if isinstance(student, Student):
            self.students.append(student)
            return f"{student.name}已入学{self.name}"
        else:
            raise TypeError("只能招收Student类型的对象")
    
    def hire_teacher(self, teacher):
        """聘用教师"""
        if isinstance(teacher, Teacher):
            self.teachers.append(teacher)
            return f"{teacher.name}已加入{self.name}"
        else:
            raise TypeError("只能聘用Teacher类型的对象")
    
    def create_course(self, course_name, teacher):
        """创建课程"""
        if isinstance(teacher, Teacher) and teacher in self.teachers:
            self.courses[course_name] = teacher
            teacher.add_course(course_name)
            return f"课程{course_name}已创建，由{teacher.name}教授"
        else:
            return "教师不在本校任职"
    
    def get_statistics(self):
        """获取统计信息"""
        return {
            "university": self.name,
            "students": len(self.students),
            "teachers": len(self.teachers),
            "courses": len(self.courses)
        }

class Animal:
    """动物基类，用于演示多态"""
    
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        """发出声音（抽象方法）"""
        raise NotImplementedError("子类必须实现make_sound方法")
    
    def move(self):
        """移动"""
        return f"{self.name}正在移动"

class Dog(Animal):
    """狗类"""
    
    def __init__(self, name, breed):
        super().__init__(name, "犬科")
        self.breed = breed
    
    def make_sound(self):
        return f"{self.name}汪汪叫"
    
    def fetch(self):
        return f"{self.name}去捡球"

class Cat(Animal):
    """猫类"""
    
    def __init__(self, name, color):
        super().__init__(name, "猫科")
        self.color = color
    
    def make_sound(self):
        return f"{self.name}喵喵叫"
    
    def climb(self):
        return f"{self.name}爬树"

class Bird(Animal):
    """鸟类"""
    
    def __init__(self, name, can_fly=True):
        super().__init__(name, "鸟类")
        self.can_fly = can_fly
    
    def make_sound(self):
        return f"{self.name}啾啾叫"
    
    def move(self):
        if self.can_fly:
            return f"{self.name}正在飞翔"
        else:
            return f"{self.name}正在走路"

def demonstrate_polymorphism():
    """演示多态性"""
    print("=== 多态性演示 ===\n")
    
    animals = [
        Dog("旺财", "金毛"),
        Cat("咪咪", "橘色"),
        Bird("小黄", True),
        Bird("企鹅", False)
    ]
    
    print("所有动物发出声音:")
    for animal in animals:
        print(f"  {animal.make_sound()}")
    print()
    
    print("所有动物移动:")
    for animal in animals:
        print(f"  {animal.move()}")
    print()

def demonstrate_inheritance():
    """演示继承"""
    print("=== 继承演示 ===\n")
    
    # 创建学生
    student = Student("张三", 20, "男", "2023001", "计算机科学")
    student.add_grade("数学", 95)
    student.add_grade("英语", 88)
    student.add_grade("编程", 92)
    
    print("学生信息:")
    print(f"  {student.introduce()}")
    print(f"  {student.study('Python')}")
    print(f"  成绩报告:\n{student.get_grade_report()}")
    print()
    
    # 创建教师
    teacher = Teacher("李老师", 35, "女", "T001", "计算机系")
    teacher.add_course("Python编程")
    teacher.add_course("数据结构")
    teacher.add_student(student)
    
    print("教师信息:")
    print(f"  {teacher.introduce()}")
    print(f"  {teacher.teach('Python编程')}")
    print(f"  {teacher.grade_student(student, 'Python编程', 96)}")
    print()

def demonstrate_composition():
    """演示组合模式"""
    print("=== 组合模式演示 ===\n")
    
    # 创建大学
    university = University("Python大学")
    
    # 创建学生和教师
    student1 = Student("王五", 19, "男", "2023002", "软件工程")
    student2 = Student("赵六", 20, "女", "2023003", "人工智能")
    teacher1 = Teacher("陈教授", 40, "男", "T002", "软件学院")
    
    # 招收学生和聘用教师
    print(university.enroll_student(student1))
    print(university.enroll_student(student2))
    print(university.hire_teacher(teacher1))
    print()
    
    # 创建课程
    print(university.create_course("机器学习", teacher1))
    print()
    
    # 统计信息
    stats = university.get_statistics()
    print("大学统计信息:")
    for key, value in stats.items():
        print(f"  {key}: {value}")
    print()

def demonstrate_special_methods():
    """演示特殊方法"""
    print("=== 特殊方法演示 ===\n")
    
    person1 = Person("张三", 25, "男")
    person2 = Person("李四", 30, "女")
    person3 = Person("张三", 25, "男")
    
    print("字符串表示:")
    print(f"  str(person1): {str(person1)}")
    print(f"  repr(person1): {repr(person1)}")
    print()
    
    print("相等比较:")
    print(f"  person1 == person2: {person1 == person2}")
    print(f"  person1 == person3: {person1 == person3}")
    print()
    
    print("属性访问:")
    person1.id = "ID001"
    print(f"  person1.id: {person1.id}")
    
    try:
        person1.id = ""  # 这会引发异常
    except ValueError as e:
        print(f"  设置空ID错误: {e}")
    print()

def demonstrate_class_methods():
    """演示类方法和静态方法"""
    print("=== 类方法和静态方法演示 ===\n")
    
    print(f"初始人口: {Person.get_population()}")
    
    person1 = Person("张三", 25)
    person2 = Person("李四", 17)
    
    print(f"创建2个人后的人口: {Person.get_population()}")
    print()
    
    print("年龄判断:")
    print(f"  25岁是否成年: {Person.is_adult(25)}")
    print(f"  17岁是否成年: {Person.is_adult(17)}")
    print()

if __name__ == "__main__":
    demonstrate_inheritance()
    demonstrate_composition()
    demonstrate_polymorphism()
    demonstrate_special_methods()
    demonstrate_class_methods()