# 第6题：容器类型的注解
# 本题使用 Python 3.9+ 的内置泛型写法：list[int]、tuple[str, int]、set[str]、dict[str, int]。
# 1. 为 numbers 添加列表类型注解，元素类型为 int。
# 2. 为 student 添加元组类型注解，依次包含 str、int、float 三种元素类型。
# 3. 为 languages 添加集合类型注解，元素类型为 str。
# 4. 为 scores 添加字典类型注解，键为 str，值为 int。
# 5. 先声明变量 names 的类型为 list[str]，不赋值；下一行再赋值为包含三个姓名的列表。
# 6. 定义空列表 empty_scores 和空字典 empty_grades，并分别添加正确的类型注解。
# 7. 定义嵌套字典 students，类型为 dict[str, list[int]]，保存每位学生的多门成绩。
# 8. 使用 type() 打印以上容器变量的实际类型。
# 9. 使用注释回答：list[int] 中的 int 约束的是列表中的什么？字典 dict[str, int] 中两个类型分别约束什么？
# 10. 使用注释回答：类型注解会在运行时自动阻止向列表中添加字符串吗？请通过实验验证。

numbers: list[int] = [10, 20, 30]
student: tuple[str, int, float] = ("小明", 21, 95.5)
languages: set[str] = {"Python", "Java", "C++"}
scores: dict[str, int] = {"小明": 85, "小红": 92}

# 请在下方添加类型注解并完成其他任务：
names: list[str]
names = ["小红", "小李", "小蓝"]

empty_scores: list[int] = []
empty_grades: dict[str, int] = {}

students: dict[str, list[int]] = {
    "小红": [54, 66, 77],
    "小李": [54, 66, 77],
    "小蓝": [54, 66, 77],
}

print(type(numbers))
print(type(student))
print(type(languages))
print(type(scores))
print(type(names))
print(type(empty_scores))
print(type(empty_grades))
print(type(students))

# 类型注解不会在 Python 运行时自动阻止不符合注解的值。
# 下面故意添加一个字符串，观察程序是否报错：
numbers.append("Python")
print(numbers)

# 1. Python 会因为添加字符串而直接报错吗？
# 不会，普通变量的类型注解不会在运行时自动执行类型检查。
# 2. list[int] 中的 int 约束的是什么？
# 约束列表中每个元素的预期类型为 int。
# 3. 字典 dict[str, int] 中，两个类型分别约束什么？
# str 约束字典的键，int 约束字典的值。
# 4. 为什么 PyCharm 可能提示类型错误，但程序仍然可以运行？
# PyCharm 会进行静态类型检查，发现 append("Python") 与 list[int] 的注解不一致并提示警告。
# 但 Python 运行时不会仅因为普通变量的类型注解而阻止这次添加，所以程序仍然可以运行。
