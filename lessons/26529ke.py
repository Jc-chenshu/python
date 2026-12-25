a = "abc"
b = a
a = "def"
print(b)  # abc
print(a)  # def
print(id(a))  # 140737488355328
print(id(b))  # 140737488355328
print(id(a) == id(b))  # True
print(a is b)  # True
print(a == b)  # True
print(a is not b)  # False
print(a != b)  # False
print(a > b)  # False
