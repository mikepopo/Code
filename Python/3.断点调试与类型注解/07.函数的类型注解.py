# 第7题：函数的类型注解
# 本题使用 Python 3.10+ 的联合类型写法：int | None。
#
# 1. 为 calculate_total 添加参数和返回值类型注解：
#    scores 是整数列表，函数返回整数。
# 2. 为 calculate_average 添加参数和返回值类型注解：
#    scores 是整数列表，函数返回浮点数；列表为空时返回 0.0。
# 3. 为 get_passed_students 添加类型注解：
#    grades 是 {姓名: 成绩} 字典，threshold 是整数，返回及格学生姓名列表。
#    threshold 默认值为 60。
# 4. 为 find_student_score 添加类型注解：
#    grades 是 {姓名: 成绩} 字典，name 是字符串；
#    找到学生时返回整数成绩，找不到时返回 None。
# 5. 为 print_student_info 添加类型注解：
#    name 是字符串，score 是整数，函数没有返回值。
# 6. 调用以上函数并打印结果，分别测试查找存在和不存在的学生。
# 7. 使用 type() 查看 find_student_score 的两种返回结果，以及 print_student_info 的返回结果。
# 8. 使用注释回答：
#    a. 函数定义中的 -> float 表示什么？
#    b. -> None 表示什么？
#    c. 类型注解会自动转换传入的参数类型，或在运行时强制检查参数类型吗？
#
# 请在下方为函数添加类型注解，并完成调用与思考题：

def calculate_total(scores):
    return sum(scores)


def calculate_average(scores):
    if len(scores) == 0:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def get_passed_students(grades, threshold=60):
    return [name for name, score in grades.items() if score >= threshold]


def find_student_score(grades, name):
    return grades.get(name)


def print_student_info(name, score):
    print(f"{name}的成绩是：{score}")


scores = [85, 92, 58, 76]
grades = {"小明": 85, "小红": 92, "小李": 58, "小王": 76}

# 请在下方调用函数并打印结果：
