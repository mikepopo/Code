# 第1题：列表的基本操作
# 定义列表，依次打印首尾元素、追加60、在20和30之间插入25、
# 删除40、将30修改为35，最后分别打印列表及其长度。

numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[-1])
numbers.append(60)
numbers.insert(2,25)
numbers.remove(40)
numbers[3] = 35
print(numbers)
print(len(numbers))
