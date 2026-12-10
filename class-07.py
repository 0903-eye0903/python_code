class Animal():#父類別
    def __init__(self, name):#建構方法
        self.name = name

    def fly(self):#一般方法
        print(f"{self.name} fly!")

class Bird(Animal):  # 子類別，繼承 Animal
    def mymethod(self):
        print("Hello World")

p = Bird("parrot")
p.fly()       # 輸出: parrot fly!
p.mymethod()  # 加上括號才會執行，輸出: Hello World
