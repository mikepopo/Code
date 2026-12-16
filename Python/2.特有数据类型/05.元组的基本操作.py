# 第5题：元组的基本操作
# 1. 打印 numbers 的第一个元素。
# 2. 使用反向索引打印最后一个元素。
# 3. 使用切片获取前3个元素。
# 4. 使用 for 循环遍历元组。
# 5. 统计元素20出现的次数。
# 6. 获取元素30第一次出现的索引。
# 7. 使用元组解包，将 student 分别赋值给 name、age、score 并打印。
# 8. 将元组 (60, 70) 拼接到 numbers 后面，生成新元组。
# 9. 定义只包含元素100的元组，并使用 type() 验证其类型。

numbers = (10, 20, 30, 20, 40, 50)
student = ("小明", 21, 95)
print(numbers[0])
print(numbers[-1])
print(numbers[0:3])
for i in numbers:
    print(i)
print(numbers.count(20))
print(numbers.index(30))

name,age,score = student
print(name)
print(age)
print(score)

a = (60, 70)
b = list(numbers)

b.extend(a)
print(tuple(b))

set1 = (100,)
print(type(set1))




# 请在下方编写答案：
