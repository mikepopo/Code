# 第8题：字典的基本操作
# 1. 使用键访问小明的成绩并打印。
# 2. 使用 get() 查询不存在的小赵的成绩，默认返回0。
# 3. 添加小赵的成绩88。
# 4. 将小红的成绩修改为95。
# 5. 使用 update() 一次添加小周的成绩76和小吴的成绩91。
# 6. 使用 pop() 删除小李，并打印被删除的成绩。
# 7. 使用 in 判断小王是否存在于字典中。
# 8. 分别使用 keys()、values()、items() 遍历并打印姓名、成绩、姓名与成绩。
# 9. 使用 len() 和 sum() 计算学生总人数及平均成绩（保留两位小数）。
# 10. 打印最终字典。

scores = {"小明": 85, "小红": 92, "小李": 78, "小王": 90}

# 请在下方编写答案：
print(scores["小明"])
print(scores.get("小赵",0))

scores["小赵"] = 88
scores["小红"] = 95

d2 = {"小周": 76, "小吴": 91}
scores.update(d2)
print(scores)

score=scores.pop("小李")
print(score)

print("小王" in scores )
for key in scores.keys():
    print(f"姓名:{key}")

for value in scores.values():
    print(f"成绩:{value}")


for key,value in scores.items():
    print(f"姓名:{key}，成绩:{value}")

print(f"总人数为：{len(scores)}")
print(f"平均成绩：{(sum(scores.values())/len(scores)):.2f}")

print(scores)


