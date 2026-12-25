f = {
	"Alice": ["Bob", "Charlie"],
	"Bob": ["Alice", "Charlie", "David"],
	"Charlie": ["Alice", "Bob", "David", "Eve"],
	"David": ["Bob", "Charlie", "Eve", "Frank", "Grace"],
	"Eve": ["Charlie", "David", "Frank", "Grace"],
	"Frank": ["David", "Eve", "Grace", "Henry", "Ivy"],
	"Grace": ["David", "Eve", "Frank", "Henry"],
	"Henry": ["Frank", "Grace", "Ivy", "Jack", "Kate"],
	"Ivy": ["Frank", "Henry", "Jack", "Kate"],
	"Jack": ["Henry", "Ivy", "Kate", "Leo", "Mike"],
	"Kate": ["Henry", "Ivy", "Jack", "Leo"],
	"Leo": ["Jack", "Kate", "Mike", "Nancy", "Oliver"]
}
#输入人员名，输出其朋友，并统计人数
# name = input("请输入人员名：")
# print(f[name])5
# print(len(f[name]))
# if name in f:
#     frinds = f[name]
#     print("朋友有：",frinds)
#     print("朋友人数：",len(frinds))
# else:
#     print("该人员不存在")
#pass #  空语句，用作占位符
#输入人员名，输出其朋友，并统计人数,并输出其朋友的朋友，并统计人数
# if name in f:
#     frinds = f[name]
#     print("朋友有：",frinds)
#     print("朋友人数：",len(frinds))
#     otherfriends = [] #  初始化一个空列表，用于存储朋友的朋友
#     for frind in frinds: #  遍历每个朋友
#         otherfriends.extend(f[frind]) #  将每个朋友的朋友添加到列表中
#     print("朋友的朋友有：",otherfriends)
#     t=set(otherfriends)
#     print("朋友的朋友人数：",len(t))
# else:
#     print("该人员不存在")
#pass
#输入两个人名，查找他/她们的共同好友，并统计人数
# name1 = input("请输入第一个人名：")
# name2 = input("请输入第二个人名：")
# if name1 in f and name2 in f:
#     penyou1 = set(f[name1])
#     penyou2 = set(f[name2])
#     #不能直接f[name1] & f[name2] ,因为f[name1]和f[name2]是列表，不能直接相与
#     #可以转换成集合，集合可以直接相与，如set(f[name1]) & set(f[name2])
#     allpenyou = penyou1 & penyou2
    
#     if allpenyou:
#         print("共同好友有：", list(allpenyou))
#         print(f"共同好友人数：{len(allpenyou)}")
#     else:
#         print("没有共同好友")

#输入人名，找出和他/她共同好友人数最多的人，并推荐给此人
name = input("请输入人员名：")
if name in f: #  检查输入的人员名是否存在于数据中
    allpenyou = [] #  初始化一个列表，用于存储所有好友及其好友的好友
    for penyou in f[name]: #  遍历该人员的所有好友
        allpenyou.append(penyou) #  将好友添加到列表中
        allpenyou.extend(f[penyou]) #  将该好友的好友也添加到列表中
    allpenyou = set(allpenyou) #  将列表转换为集合去重，并移除人员自己
    allpenyou.remove(name)
    allpenyou = list(allpenyou)
    maxnum = 0 #  初始化最大共同好友数和对应的人员名
    maxname = ""
    for penyou in allpenyou: #  遍历所有好友，找出共同好友最多的人
                if penyou in f: #  确保该好友存在于数据中
                    num = len(set(f[penyou]) & set(allpenyou)) #  计算共同好友数量
                    if num > maxnum: #  更新最大共同好友数和对应的人员名
                        maxnum = num
                        maxname = penyou
                else:
                    continue #  如果好友不在数据中，跳过循环
    print(f"和{name}共同好友人数最多的人是{maxname}，推荐给{name}，共同好友人数为{maxnum}")
else:
    print("该人员不存在") #  如果输入的人员不存在，提示用户重新输入
    print("请重新输入人员名")






