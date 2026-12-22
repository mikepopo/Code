# 第2题：函数步入与步出
# 本题不需要修改程序，请通过 PyCharm Debug 观察函数调用过程。
# 1. 在 result = calculate(3, 4) 这一行设置断点，启动 Debug。
# 2. 第一次到达断点时，观察 result 是否已经存在。
# 3. 按 F7（Step Into）进入 calculate，记录 a、b 的值。
# 4. 在 calculate 中使用 F8 执行 total = a + b，记录 total 的值。
# 5. 在 square(total) 调用所在行按 F7，进入 square，记录 x 的值。
# 6. 观察调用栈中从当前函数到模块的调用顺序。
# 7. 按 Shift+F8（Step Out）返回 calculate，记录 squared 的值（若尚未赋值则再执行赋值行）。
# 8. 再按 Shift+F8 返回模块，记录 result 的值（若尚未赋值则再执行赋值行）。
# 9. 说明 Step Into、Step Over、Step Out 的区别。

def square(x):
    return x * x


def calculate(a, b):
    total = a + b
    squared = square(total)
    return squared


result = calculate(3, 4)
print(result)

# 请在下方填写调试观察结果：
# 第一次到达断点时，result 不存在。
# 进入 calculate 后，a=3，b=4。
# 执行加法后，total=7。
# 进入 square 后，x=7。
# 调用栈顺序（从栈顶到栈底）：square 到 calculate 到 main（模块）。
# 返回 calculate 并完成赋值后，squared=49。
# 返回主程序并完成赋值后，result=49。
# Step Into：步入，直接进入函数。
# Step Over：不会进入函数，直接步过，执行下一步。
# Step Out：步出，执行完函数，并返回。
