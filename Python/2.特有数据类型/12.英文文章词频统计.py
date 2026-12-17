# 第12题：五种数据类型综合挑战（英文文章词频统计系统）
# 1. 将字符串中的所有英文字母转换为小写。
# 2. 去除字符串中的标点符号（.、!、,）。
# 3. 将字符串分割为单词列表。
# 4. 统计文章中的单词总数。
# 5. 获取所有不重复的单词，并统计其数量。
# 6. 使用字典统计每个单词出现的次数。
# 7. 筛选出现次数大于等于2的单词，生成新字典。
# 8. 将词频字典转换成由元组组成的列表，按照出现次数从高到低排序。
#    出现次数相同时，保持单词在原文中首次出现的顺序。
# 9. 获取出现次数最多的3个单词。
# 10. 将前三个单词用 " -> " 连接。
# 要求：打印各步结果，不使用 collections.Counter 等库辅助统计。

text = "Python is easy. Python is powerful! I love Python, and I love coding."

# 请在下方编写答案：
text1 = text.lower()
print(text1)

text2 = text1.replace(".","").replace("!","").replace(",","")
print(text2)

text3 = text2.split(" ")
print(text3)

count = 0
for i in text2:
    if i == " ":
        count+=1
print(count+1)

# 5. 获取所有不重复的单词，并统计其数量。
set1 = set(text3)
print(set1)
print(len(set1))

#6. 使用字典统计每个单词出现的次数。
dict2 = {}
for i in text3:
    dict2[i] = dict2.get(i,0) + 1
print(dict2)

# 7. 筛选出现次数大于等于2的单词，生成新字典。
dict3 = {}
for k,v in dict2.items():
    if v>=2:
        dict3[k] = v
print(dict3)

# 8. 将词频字典转换成由元组组成的列表，按照出现次数从高到低排序。
#    出现次数相同时，保持单词在原文中首次出现的顺序。

# [("python",3),('is': 2)]
list1 = []
for k,v in dict2.items():
    list1.append((k,v))
print(list1)
list1.sort(key=lambda m:m[1],reverse=True)
print(list1)

#9. 获取出现次数最多的3个单词

list2 = []
for i in range(3):
    word,_ = list1[i]
    list2.append(word)
print(list2)

#10. 将前三个单词用 " -> " 连接。
print(" -> ".join(list2))


