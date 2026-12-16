# 第11题：五种数据类型的基本运算
# 1. 使用 + 拼接 list1 与 list2，使用 * 将 list1 重复2次，分别打印。
# 2. 使用 == 比较 list1 与 list2，说明结果与元素顺序的关系（注释）。
# 3. 使用 + 拼接 tuple1 与 tuple2，使用 * 将 tuple1 重复2次，并使用 == 比较两个元组。
# 4. 使用 + 拼接 str1 与 str2，中间加一个空格；使用 * 将 str1 重复3次。
# 5. 使用 == 比较 str1 与 str1.lower()，说明字符串比较是否区分大小写（注释）。
# 6. 使用 | 和 - 计算 set1 与 set2 的并集和差集，使用 == 比较它们。
# 7. 使用 == 比较 dict1 与 dict2，说明键值对的插入顺序是否影响字典相等性（注释）。
# 8. 使用注释说明列表、元组、字符串、集合、字典中，哪些支持 + 拼接，哪些支持 * 整数重复。

list1 = [1, 2, 3]
list2 = [3, 2, 1]
tuple1 = (1, 2, 3)
tuple2 = (3, 2, 1)
str1 = "Python"
str2 = "Code"
set1 = {1, 2, 3}
set2 = {3, 2, 1}
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 2, "a": 1}

# 请在下方编写答案：

print(list1+list2)
print(list1*2)
print(list1 == list2) #影响结果

print(tuple1+tuple2)
print(tuple1*2)
print(tuple1 == tuple2)

print(str1+" "+str2)
print(str1*3)
print(str1 == str1.lower()) #区分大小写

print(set1 | set2)
print(set1 - set2)
print(set1 == set2) #相等

print(dict1 == dict2)#键值对的顺序不影响结果
# 列表、元组、字符串符合 + 拼接， * 整数重复