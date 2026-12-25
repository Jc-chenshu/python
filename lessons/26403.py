# ... existing code ...
students = [
    ["zhangsan", 60],
    ["lisi", 50],
    ["wangwu", 75],
    ["zhaoliu", 96],
    ["sunqi", 62]
]
# 请对 students 进行排序：
# 1. 按照人名排序（拼音）
# 2. 按照分数从高到低进行排序

# 1. 按照人名排序（拼音）
sorted_by_name = sorted(students, key=lambda x: x[0])
print("按人名排序：")
for student in sorted_by_name:
    print(student)

# 2. 按照分数从高到低进行排序
sorted_by_score = sorted(students, key=lambda x: x[1], reverse=True)
print("\n按分数从高到低排序：")
for student in sorted_by_score:
    print(student)

