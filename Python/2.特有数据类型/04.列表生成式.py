
odd = [i for i in range(1,21) if i % 2 == 1]
print(odd)

num1 = [i*i*i for i in range(1,11)]
print(num1)

randindex = [i for i in range(1,51) if i%3==0 and i%5!=0]
print(randindex)

numbers = [-5, 3, -2, 8, 0, 6, -1]
num2 = [numbers[i]**2 for i in range(len(numbers)) if numbers[i]>0 ]
print(num2)

matrix = [[1, 2], [3, 4], [5, 6]]


flat = [j for i in range(len(matrix)) for j in matrix[i]]
print(flat)



