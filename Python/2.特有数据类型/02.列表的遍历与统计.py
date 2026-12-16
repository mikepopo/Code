# 第2题：列表的遍历与统计
# 遍历成绩，统计人数、总分、平均分（保留两位小数）、最高分、最低分、92分人数及及格人数。

scores = [85, 92, 78, 92, 60, 45, 88]
for i in range(len(scores)):
    print(scores[i])
print(f"学生总人数：{len(scores)}")
sum1=0
for i in range(len(scores)):
    sum1+=scores[i]
print(f"成绩总和：{sum1}")
print(f"平均成绩：{(sum1/len(scores)):.2f}")
print(f"最高成绩：{max(scores)}")
print(f"最低成绩：{min(scores)}")
count=0
num=0
for i in range(len(scores)):
    if scores[i]==92:
        count+=1
    if scores[i]>= 60:
        num+=1
print(f"92分人数：{count}")
print(f"及格人数：{num}")
