import random

arr=[]
for i in range(0, 100):
    random.randint(0, 100)
    arr.append(random.randint(0, 100))
print(arr)
max_sum = arr[0]
min_sum = arr[0]
for i in arr:
    if i > max_sum:
        max_sum = i
    if i < min_sum:
        min_sum = i
print(f"max为{max_sum}")
print(f"min为{min_sum}")
