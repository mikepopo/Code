# 第5题：实例对象的类型注解
# 1. 为 student1、student2 添加正确的 Student 类型注解。
# 2. 为 book 添加正确的 Book 类型注解。
# 3. 先声明变量 student3 的类型为 Student，不赋值，再创建实例（姓名：小王，成绩：88）。
# 4. 为 student1.name、student1.score 的读取结果分别定义带 str、int 注解的变量 name、score，并打印。
# 5. 打印 student1、student2、student3、book 的实际类型（使用 type()）。
# 6. 使用 isinstance() 判断 student1 是否为 Student 实例、book 是否为 Student 实例。
# 7. 定义变量 obj: Student = Book("Python基础")，打印其实际类型，并用注释回答：
#    类型注解能否强制限制实例对象的类型？obj 实际属于哪个类？

# 类已提供，本题只需要修改和编写变量定义，不需要修改类。
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score


class Book:
    def __init__(self, title):
        self.title = title


student1: Student = Student("小明", 85)
student2: Student = Student("小红", 92)
book: Book = Book("Python入门")

# 请修改上面的实例变量定义，并在下方完成剩余任务：
student3:Student
student3 = Student("小王", 88)
name:str = student1.name
score:int = student1.score
print(name)
print(score)

print(type(student1))
print(type(student2))
print(type(book))
print(type(student3))

bool1 = isinstance(student1, Student)
print(bool1)
bool2 = isinstance(book, Student)
print(bool2)

obj: Student = Book("Python基础")

print(type(obj))

# 1. 类型注解能否强制限制实例对象的类型？
# 不能
# 2. obj 实际属于哪个类？
# Book类
# 3. 为什么 PyCharm 可能会提示类型错误，但程序仍然可以运行？
# PyCharm 会进行静态类型检查，发现 Student 注解与 Book 实际赋值类型不一致并提示警告。
# Python 运行时不会强制检查普通变量的类型注解，因此程序仍可运行；obj 实际是 Book 类的实例。
