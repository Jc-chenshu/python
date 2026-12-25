a=True
b=False
print(a and b)
print(a or b)
print(not a)
print(not b)
a=input("请输入成绩：")
try:
    a=float(a)
    # 添加范围验证
    if a < 0 or a > 100:
        print("成绩必须在 0-100 之间")
        exit()
except ValueError:
    print("输入错误，请输入数字")
    exit()

if a>=90:
    print("优秀")
elif a>=80:
    print("良好")
elif a>=70:
    print("中等")
elif a>=60:
    print("及格")
else:
    print("不及格")