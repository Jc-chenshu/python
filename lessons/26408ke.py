# class Student#：
#     #构造函数，一般用来初始化操作
#     #self代表类的实例
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def say_hello(self):
#         print(f"大家好，我叫{self.name}，今年{self.age}岁。")
# s1= Student('张三',18)
# s1.say_hello()



# 拥有变量model(型号)、 speed(当前时速)
# 拥有变量color(颜色)、max_speed(最高时速) ；
# 拥有方法accelerate(加速)。接受形参，表示加速的量(如果减速则取负值)；
# 当加速导致当前时速超过最高时速限制，则打印错误消息；
# 当减速导致速度小于0，也打印错误消息。

# ... existing code ...
class Car:
    def __init__(self,model,color,max_speed):
        self.model = model
        self.color = color
        self.max_speed = max_speed
        self.speed = 0
    def accelerate(self,speed):
        if self.speed + speed > self.max_speed:
            print("错误：不能超过最大时速")
        elif self.speed + speed < 0:
            print("错误：不能below 0")
        else:
            self.speed += speed
            print(f"当前速度：{self.speed} km/h")
    
    def get_speed(self):
        return self.speed

# 测试代码
car1 = Car('Tesla', '红色', 200)
print(f"车型：{car1.model}, 颜色：{car1.color}")
car1.accelerate(50)
car1.accelerate(100)
car1.accelerate(100)  # 这会触发超速错误
car1.accelerate(-30)
print(f"最终速度：{car1.get_speed()} km/h")