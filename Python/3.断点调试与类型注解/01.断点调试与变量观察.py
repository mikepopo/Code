# 第1题：断点调试与变量观察
# 本题不需要修改程序，请使用 PyCharm 的 Debug 功能观察执行过程。
# 1. 在 total += score 一行设置断点，启动 Debug。
# 2. 第一次停在断点时，记录 score、total、count 的值（该行尚未执行）。
# 3. 使用 Step Over 执行 total += score，记录三个变量的值。
# 4. 使用 Resume Program 到达第二次断点，记录三个变量的值。
# 5. 继续调试直到第三次断点，记录三个变量的值。
# 6. 运行至结束，记录 total、count、average 的最终值。
# 7. 在下方以注释形式填写观察结果，并说明断点所在行是否已经执行。

scores = [85, 92, 78]
total = 0
count = 0

for score in scores:
    total += score
    count += 1

average = total / count
print(f"总成绩：{total}，平均成绩：{average:.2f}")

# 请在下方填写调试观察结果：
# 第一次到达断点：score=85, total=0, count=0
# 第一次按 F8 后：score=85, total=85, count=0
# 第二次到达断点：score=92, total=85, count=1
# 第三次到达断点：score=78, total=177, count=2
# 程序运行结束：score=78, total=255, count=3
# 85.0，停在断点时，该行代码未执行
