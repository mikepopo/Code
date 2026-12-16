# 第6题：字符串的基本操作
# 1. 打印字符串的第一个字符和最后一个字符（使用反向索引）。
# 2. 使用切片获取 Python 和 Programming 两个单词（分别打印）。
# 3. 使用切片反转整个字符串。
# 4. 使用 for 循环遍历字符串，统计字母 o 出现的次数（不使用 count）。
# 5. 使用 count() 统计字母 m 出现的次数。
# 6. 使用 find() 查找 Programming 第一次出现的起始索引。
# 7. 使用 replace() 将 Python 替换为 Java，保存并打印新字符串。
# 8. 使用 + 拼接字符串和 " is fun"，打印拼接结果。
# 9. 打印原始字符串，验证原字符串没有被修改。

text = "Python Programming"

# 请在下方编写答案：
print(text[0],text[-1])
get_value1 = text[0:6]
get_value2 = text[7:]
print(get_value1)
print(get_value2)

print(text[-1::-1])

count = 0
for i in text:
    if i == "o":
        count+=1
print(count)

print(text.count("m"))
print(text.find("Programming"))
newstr = text.replace("Python","Java")
print(newstr)

print(text + " is fun")
print(text)

