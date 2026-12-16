

numbers = [8, 3, 12, 5, 9, 1, 6, 15, 4, 10]

print(f"前3个元素：{numbers[:3]}")
print(f"后3个元素：{numbers[-3:]}")
print(f"指定区间：{numbers[2:6]}")
print(f"间隔取值：{numbers[::2]}")
print(f"切片反转：{numbers[::-1]}")


nums = sorted(numbers)
print(f"升序排序：{nums}")
print(numbers)

numbers.sort(reverse=True)
print(f"降序排序：{numbers}")

numbers.reverse()
print(f"反转列表：{numbers}")