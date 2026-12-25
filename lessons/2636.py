# -*- coding: utf-8 -*-
print("hello,world")
print("你好，世界")# for i in range(1,101):
#     if i%2==0:
#         print(i)
# i=1
# while i<=100:
#     if i%2==0:
#         print(i)
#     i+=1



# ... existing code ...
# 五位数中，打印所有的回文数并计算个数
# palindromes = [i for i in range(10000, 100000) if str(i) == str(i)[::-1]]
# for num in palindromes:
#     print(num)
# print(f"共有{len(palindromes)}个回文数")



#一球从高处自由落下，每次落地后反跳回原高度的一半，再落下。如果高度小于 20cm则不再反弹。请问初始高度为h 时，小球能反弹几次？
def bounce(h):
    count = 0
    height = h
    
    while height >= 20:
        height = height / 2
        if height >= 20:
            count += 1
    
    return count

h = float(input("请输入初始高度"))
result = bounce(h)
print(f"小球能反弹 {result} 次")









