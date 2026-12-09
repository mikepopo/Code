# #第1题：计算圆的面积和周长
# #输入圆的半径，计算圆的面积和周长，取 π = 3.1415926，计算结果保留两位小数。
# pi = 3.1415926
# r = int(input("请输入圆的半径:"))
# print(f"圆的面积：{pi*r*r:.2f}")
# print(f"圆的周长：{pi*2*r:.2f}")
#
# # 第2题：时间转换
# #输入一个非负整数，表示总秒数，将其转换为小时、分钟和秒。
# total = int(input("请输入总秒数："))
# h = total//3600
# m = (total - h*3600)//60
# s = total - h*3600 - m*60
#
# print(f"转换结果：{h}小时{m}分钟{s}秒")
#
#
# # 第3题：提取整数的各位数字
# # 输入一个三位正整数，分别输出其百位、十位、个位数字，并计算各位数字之和。
# num = int(input("输入一个三位正整数:"))
# ge = num % 10
# shi = num//10 %10
# bai = num//100 % 10
# print("百位：",bai)
# print("十位：",shi)
# print("个位：",ge)
# print("各位数字之和：",ge+shi+bai)
# print("反转后的整数：",ge*100+shi*10+bai)

# 第4题：商品结算系统
#输入商品名称、商品单价、购买数量和付款金额，计算总金额和找零金额。
# name = input("请输入商品名称：")
# price = float(input("请输入商品单价："))
# num = int(input("请输入购买数量："))
# total = float(input("请输入付款金额："))
#
# print("="*20)
# print(f"商品名称：{name}")
# print(f"商品单价为：{price:.2f}")
# print(f"购买数量为：{num}")
# print(f"商品总价：{price*num:.2f}")
# print(f"付款金额：{total}")
# print(f"找零金额{total-price*num:.2f}")
# print("="*20)

#第5题：判断闰年
#输入一个年份，判断该年份是否为闰年。
year = int(input("输入一个年份："))
if year % 400 == 0 or (year % 4 == 0 and year % 100 !=0):
    print(f"{year}年是闰年")
else:
    print(f"{year}年不是闰年")
