info = {
    "刘雨桐": 98,
    "张子涵": 90,
    "陈思远": 88,
    "王梓涵": 72,
    "张子轩": 55,
    "李欣怡": 85,
    "赵浩然": 68,
}

all_score = sum(info.values())
advtge = all_score / len(info)
max_score = max(info.values())
max_name = [name for name, score in info.items() if score == max_score]
print("平均是：", advtge)
print("最高分学生是:  最高分是：", max_name, max_score)
