# 第10题：五种数据类型综合练习（学生选课与成绩统计）
# 1. 遍历 records，使用元组解包获取姓名、课程、成绩。
# 2. 使用集合收集所有不重复的课程，并打印。
# 3. 将 records 转换成嵌套字典：{姓名: {课程: 成绩}}，打印结果。
# 4. 使用字典生成式计算每位学生的平均成绩（保留两位小数），打印结果。
# 5. 使用列表生成式筛选平均成绩大于等于85分的学生姓名。
# 6. 将第5步的姓名列表按平均成绩从高到低排序（可使用 sort 或 sorted 的 key 参数）。
# 7. 使用字符串 join() 将排序后的姓名用逗号连接，打印结果。
# 8. 找出小明和小红共同选修的课程，以及小明选修但小红没有选修的课程。

records = [
    ("小明", "Python", 90),
    ("小明", "数学", 86),
    ("小红", "Python", 95),
    ("小红", "英语", 91),
    ("小李", "数学", 78),
    ("小李", "英语", 82),
]

# 请在下方编写答案：
for i in records:
    name,course,grade = i[0],i[1],i[2]
    print(name,course,grade)

course1 = set()
for i in records:
    name, course, grade = i[0], i[1], i[2]
    course1.add(course)
print(course1)

dict1 = {}
for name, course, grade in records:
    dict1.setdefault(name,{})[course]=grade
print(dict1)

students = {name for name,_,_ in records}

dict2 = {
    stuname:round(
        sum(g for n,_,g in records if n == stuname)/
        len([g for n,_,g in records if n == stuname])

    ,2)
        for stuname in students
}

print(dict2)

list2 = [name for name,value in dict2.items() if value>=85]
print(list2)

ranked = sorted(list2,key=lambda name: dict2[name],reverse=True)
print(ranked)

str1 = ",".join(ranked)
print(str1)

set1 = {course for name,course,grade in records if name == "小明" }
set2 = {course for name,course,grade in records if name == "小红" }
print(set1&set2)
print(set1-set2)