# 第7题：集合的基本操作
# 1. 将 numbers 转换为集合，实现自动去重，并打印集合。
# 2. 使用 add() 添加元素7。
# 3. 使用 update() 一次添加元素8和9。
# 4. 使用 remove() 删除元素2。
# 5. 使用 discard() 尝试删除不存在的元素100，程序不能报错。
# 6. 使用 in 判断元素5是否存在于集合中。
# 7. 使用 for 循环遍历集合，并打印每个元素。
# 8. 分别计算 A 和 B 的并集、交集、差集（A-B）、对称差集。
# 9. 使用集合生成式生成1~10之间所有偶数的平方。

numbers = [1, 2, 2, 3, 4, 4, 5, 6]
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

# 请在下方编写答案：
a = set(numbers)
print(a)

a.add(7)
print(a)

a.update([8,9])
print(a)

a.remove(2)
print(a)

a.discard(100)
print(a)

print(5 in a)

for i in a:
    print(i)

print(A&B)
print(A|B)
print(A-B)
print(A^B)

set1 = {i*i for i in range(1,11) if i%2==0}
print(set1)
