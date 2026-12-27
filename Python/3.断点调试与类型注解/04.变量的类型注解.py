# 第4题：变量的类型注解
# 1. 为 name、age、height、is_student 添加正确的变量类型注解。
# 2. 定义变量 score，注解为 float，赋值为 91.5。
# 3. 先只声明变量 city 的类型为 str，不赋值；下一行再赋值为 "长春"。
# 4. 将字符串 raw_age 转换成整数，保存到带有 int 类型注解的变量 converted_age 中。
# 5. 打印以上所有变量及其实际类型（使用 type()）。
# 6. 在注释中回答：如果变量定义为 number: int = "123"，
#    Python 是否会自动转换类型或仅因类型注解而报错？number 的实际类型是什么？
#    可以临时编写代码实验并观察 PyCharm 的提示。

name:str = "小明"
age:int = 21
height:float = 1.75
is_student:bool = True
raw_age:str = "22"

# 请修改上面的变量定义，并在下方完成剩余任务：

score:float = 91.5
city:str
city = "长春"
converted_age:int = int(raw_age)
print(name,type(name))
print(age,type(age))
print(height,type(height))
print(is_student,type(is_student))
print(raw_age,type(raw_age))
print(score,type(score))
print(city,type(city))
print(converted_age,type(converted_age))

number: int = "123"
print(number)
print(type(number))

# 1. Python 会因为类型注解不匹配而直接报错吗？
#不会
# 2. Python 会自动将字符串 "123" 转换为整数吗？
# 不会
# 3. number 的实际数据类型是什么？
#str
# 4. 类型注解与 int() 类型转换有什么区别？
#类型注解是对变量的注释，而int() 类型转换直接改变了数据类型