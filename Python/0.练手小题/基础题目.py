#第1题：计算圆的面积和周长
#输入圆的半径，计算圆的面积和周长，取 π = 3.1415926，计算结果保留两位小数。
pi = 3.1415926
r = int(input("请输入圆的半径:"))
print(f"圆的面积：{pi*r*r:.2f}")
print(f"圆的周长：{pi*2*r:.2f}")

# 第2题：时间转换
#输入一个非负整数，表示总秒数，将其转换为小时、分钟和秒。
total = int(input("请输入总秒数："))
h = total//3600
m = (total - h*3600)//60
s = total - h*3600 - m*60

print(f"转换结果：{h}小时{m}分钟{s}秒")


# 第3题：提取整数的各位数字
# 输入一个三位正整数，分别输出其百位、十位、个位数字，并计算各位数字之和。
num = int(input("输入一个三位正整数:"))
ge = num % 10
shi = num//10 %10
bai = num//100 % 10
print("百位：",bai)
print("十位：",shi)
print("个位：",ge)
print("各位数字之和：",ge+shi+bai)
print("反转后的整数：",ge*100+shi*10+bai)

#第4题：商品结算系统
#输入商品名称、商品单价、购买数量和付款金额，计算总金额和找零金额。
name = input("请输入商品名称：")
price = float(input("请输入商品单价："))
num = int(input("请输入购买数量："))
total = float(input("请输入付款金额："))

print("="*20)
print(f"商品名称：{name}")
print(f"商品单价为：{price:.2f}")
print(f"购买数量为：{num}")
print(f"商品总价：{price*num:.2f}")
print(f"付款金额：{total}")
print(f"找零金额{total-price*num:.2f}")
print("="*20)

#第5题：判断闰年
#输入一个年份，判断该年份是否为闰年。
year = int(input("输入一个年份："))
if year % 400 == 0 or (year % 4 == 0 and year % 100 !=0):
    print(f"{year}年是闰年")
else:
    print(f"{year}年不是闰年")

#第6题：三个数字排序
#输入三个数字，将它们按照从小到大的顺序输出。
a = int(input("请输入第一个数字："))
b = int(input("请输入第二个数字："))
c = int(input("请输入第三个数字："))
max = c if c>(a if a>b else b) else (a if a>b else b)
min = c if c<(a if a<b else b) else (a if a<b else b)
mid = a+b+c-max-min

# 只使用条件判断和变量交换进行排序
if a > b:
    a, b = b, a

if a > c:
    a, c = c, a

if b > c:
    b, c = c, b

print(f"排序结果：{min}<{mid}<{max}")
print(f"排序结果：{a}<{b}<{c}")


#第7题：判断三角形类型
#输入三条边的长度，判断能否构成三角形。如果能够构成三角形，进一步判断其类型。
#需要区分等边三角形、等腰三角形、普通三角形，以及是否为直角三角形。
a = int(input("请输入第一条边："))
b = int(input("请输入第二条边："))
c = int(input("请输入第三条边："))

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    print("可以构成三角形")
    if a == b or a == c or b==c:
        print("类型：普通三角形")
    if a*a+b*b==c*c or b*b+c*c==a*a or a*a+c*c==b*b:
        print("类型：直角三角形")
else:
    print("构不成三角形")

#第8题：简易计算器
#输入两个数字和一个运算符，根据运算符进行相应的计算。
a = float(input("请输入第一个数字："))
sign = input("请输入运算符：")
b = float(input("请输入第二个数字："))

if sign == "+":
    print(f"计算结果:{a}{sign}{b}={a+b}")
elif sign == "-":
    print(f"计算结果:{a}{sign}{b}={a-b}")
elif sign == "*":
    print(f"计算结果:{a}{sign}{b}={a*b}")
elif sign == "/":
    if b==0:
        print("除数不能为0")
    else:
        print(f"计算结果:{a}{sign}{b}={a/b}")
elif sign == "//":
    if b==0:
        print("除数不能为0")
    else:
        print(f"计算结果:{a}{sign}{b}={a//b}")
elif sign == "%":
    print(f"计算结果:{a}{sign}{b}={a%b}")

elif sign == "**":
    print(f"计算结果:{a}{sign}{b}={a**b}")

#第9题：阶梯电费计算
number = float(input("请输入用电量："))
if number <= 100:
    fee = number * 0.5
if 100<number <200:
    fee = 100*0.5+(number-100)*0.75
if number>= 200:
    fee = 100*0.5+100*0.75+(number-200)*1

# print(f"总电费：{fee}元")

#第10题：数列求和
#输入一个正整数 n，分别计算以下三个数列的和：
n = int(input("请输入n："))
sum1 = 0
sum2 = 0
sum3 = 0
for i in range(1,n+1):
    sum1+=i
print(f"整数之和：{sum1}")

for i in range(1,n+1):
    sum2+=i*i
print(f"平方之和：{sum2}")

for i in range(1,n+1):
    sum3+=1/i
print(f"平方之和：{sum3}")

#第11题：整数反转
#输入一个非负整数，将其数字顺序反转，并统计该整数的位数。
n = int(input("请输入整数:"))
sum = 0
flag = 0
while n % 10 != 0:
    flag += 1
    m = n % 10
    sum=sum*10+m
    n = n//10
print(f"整数位数：{flag}")
print(f"反转结果：{sum}")

#第12题：寻找水仙花数
#水仙花数是指一个三位数，其各位数字的立方和等于它本身。
for i in range(100,1000):
    ge = i%10
    shi = i//10%10
    bai = i//100%10
    if i == ge**3 + shi**3 + bai**3:
        print(i)

#第13题：寻找最大公约数和最小公倍数
#输入两个正整数，计算它们的最大公约数和最小公倍数。
a = int(input("请输入第一个整数："))
b = int(input("请输入第二个整数："))

if a > b:
    a,b = b,a

def result1(a,b):
    for i in range(1,b+1):
        if (a*i)%b == 0:
            print(a*i)
            break
def result2(a,b):
    while a % b !=0:
        a,b = b,a % b
    else:
        print(b)

result1(a,b)
result2(a,b)

#第14题：用户登录系统
#假设正确的用户名为 admin，密码为 123456。
user = "admin"
password = "123456"



for i in range(1,4):
    admin_user = input("请输入用户名：")
    admin_password = input("请输入密码：")
    if user == admin_user and password == admin_password :
        print("登录成功，欢迎使用系统！")
        break
    else:
        print(f"登录失败，剩余{3-i}次机会！")
else:
    print("连续三次失败,锁定账户")


#第15题：打印星号图形
#输入一个正整数 n，打印以下四种图形。
#图形一：直角三角形
n = int(input("请输入一个正整数:"))
for i in range(1,n+1):
    print("*"*i)

# 图形二：倒三角形

for i in range(1,n+1):
    print("*"*(n+1-i))

#图形三：等腰三角形
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*(i-1)+1))

#图形四：菱形
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*(i-1)+1))
for i in range(1,n):
    print(" "*i,end="")
    print("*"*(2*(n-i)-1))

