class Emp():  # 父類別
    def __init__(self):
        self.salary = 0

    def set_salary(self, salary):
        if (salary > 40000):
            self.salary = 40000
        else:
            self.salary = salary

    def showSal(self):
        print(f"salary={self.salary}")  # 修正 1：加上 {}


class Manager(Emp):  # 子類別
    def __init__(self):
        super().__init__()  # 呼叫父類別建構方法
        self.bonus = 0      # 修正 4：統一拼字為 bonus

    def set_salary(self, salary):  # override
        if (salary > 60000):       # 修正 2：補上冒號與上限設定
            self.salary = 60000
        else:
            self.salary = salary

    def showSal(self):  # override
        print(f"salary={self.salary + self.bonus}")


Mary = Manager()
Mary.set_salary(70000)  # 修正 3：改用物件 Mary 呼叫
Mary.bonus = 2000
Mary.showSal()          # 輸出: salary=62000
