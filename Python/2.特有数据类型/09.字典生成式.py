# 第9题：字典生成式
# 必须使用字典生成式完成以下任务：
# 1. 生成1~5的整数与其平方组成的字典。
# 2. 根据 names 和 grades 生成姓名到成绩的字典（可使用 zip）。
# 3. 从第2步的字典中筛选成绩大于等于60的学生，生成新字典。
# 4. 给第2步的所有学生加5分，最高不超过100分，生成新字典。
# 5. 将 codes 字典的键和值互换，生成新字典。
# 6. 打印以上各步结果，并打印第2步的原始成绩字典，验证未被修改。

names = ["小明", "小红", "小李", "小王"]
grades = [85, 98, 58, 60]
codes = {"Python": "py", "Java": "java", "C++": "cpp"}

# 请在下方编写答案：

dict1 = {i:i*i for i in range(1,6)}
print(dict1)

dict2 = {name:grades for name,grades in zip(names,grades )}
print(dict2)

dict3 = {name:grade for name, grade in dict2.items() if grade >= 60}
print(dict3)

dict4 = {name:min(grade + 5, 100) for name, grade in dict2.items()  }
print(dict4)

dict5 = {value:key for key,value in codes.items()}
print(dict5)

print(dict2)


