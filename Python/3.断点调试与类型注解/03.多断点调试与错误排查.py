# 第3题：多断点调试与错误排查
# 预期：筛选出所有及格成绩（大于等于60），并计算及格学生的平均成绩。
# 目前程序存在两处逻辑错误，请使用 PyCharm Debug 定位并修复。
# 1. 在 if score > 60 和 average = total / len(scores) 两行设置断点。
# 2. 按 F9 在断点间继续执行，观察 score、passed 和 total 的变化。
# 3. 记录 score 等于60时，条件判断的结果，并使用 F8 观察该成绩是否被加入列表。
# 4. 到达第二个断点时，记录 passed 和 total 的值，并分析平均成绩计算的问题。
# 5. 修复两处错误，使输出与预期一致。
# 6. 在文件末尾以注释说明两处错误的原因及调试观察结果。
# 预期输出：
# 及格成绩：[85, 60, 92, 78]
# 及格人数：4
# 及格平均成绩：78.75

scores = [85, 45, 60, 92, 78]
passed = []
total = 0

for score in scores:
    if score >= 60:
        passed.append(score)
        total += score

average = total / len(passed)
print(f"及格成绩：{passed}")
print(f"及格人数：{len(passed)}")
print(f"及格平均成绩：{average:.2f}")

# 请在下方填写调试观察结果及错误原因：
# 原程序 score 等于60时，score > 60 的结果为 False，因此没有加入 passed。
# 到达第二个断点时，passed = [85, 92, 78]，total = 255。
# 原程序平均成绩：51.0。
# 修改方法：average = total / len(passed)，分母应为及格人数。
# 修改方法：if score >= 60，及格条件应包含60分。
