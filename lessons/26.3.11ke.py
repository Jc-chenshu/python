# 定义一个多行字符串s，包含一首古诗
s="""锄禾日当午，
汗滴禾下土，
谁知盘中餐，
粒粒皆辛苦。"""
# 打印字符串s
print(s)
# 初始化变量a并赋值为1
a=1;
# 初始化变量b并赋值为2
b=2;
# 打印a和b的和，并将结果转换为字符串
print("a+b="+str(a+b))
# 初始化字符串变量d并赋值为"111"
d="111";
# 初始化字符串变量c并赋值为"222"
c="222";
# 打印字符串d和c的拼接结果
print(d+c)

# 重复输入输入一个数a,如果>=90,输出“优秀”,如果>=80，输出“良好”，如果>=70,输出“中等”如果>=60,输出“及格”,否则输出“不及格”，并判断是否为数字，知道输入“brek”结束程序
print("请输入成绩（输入 'break' 退出程序）：")

while True:
    # 1. 先获取输入的字符串
    user_input = input("请输入成绩：")
    
    # 2. 判断退出指令（修正拼写错误 break）
    if user_input == "break":
        print("程序结束。")
        break
    
    # 3. 尝试转换为数字并处理逻辑
    try:
        score = float(user_input)
        
        # 检查范围
        if score < 0 or score > 100:
            print("错误：成绩必须在0-100之间，请重新输入")
            continue
        
        # 完整的评分逻辑
        if score >= 90:
            print("优秀")
        elif score >= 80:
            print("良好")
        elif score >= 70:
            print("中等")
        elif score >= 60:
            print("及格")
        else:
            print("不及格")
            
    except ValueError:
        print("错误：请输入有效的数字")

# while True:
#     try:
#         score = int(input("请输入成绩："))
#         # 检查成绩是否在0-100范围内
#         if score < 0 or score > 100:
#             print("错误：成绩必须在0-100之间，请重新输入")
#             continue  # 跳过本次循环，重新输入
        
#         if score > 60:
#             print("通过")
#         else:
#             print("不及格")
#     except ValueError:
#         print("错误：请输入有效的数字")





