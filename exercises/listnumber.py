number = [1,2,3,4,666]
max_number=max(number)
print(max_number)
number.insert(0,0)  #insert：在某一位添加
number.append(0)    #append：在末尾添加
number.insert(1,5)
print(number)
input_number = int(input("请输入数字：")) 
# input() 函数无论键入什么，返回的结果永远是字符串类型
# 此处 int() 的作用是将 input() 获取的字符串转换为整数
number.append(input_number) #添加键入的数字
print(number)
number[0] = 666 #修改缩印0位置的值
number.remove(666) #删除列表中第一个值为666的元素
print(len(number)) #长度（元素个数）
print(type(number)) #类型
print(number)