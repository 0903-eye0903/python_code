# 類別 == 藍圖 == 紅豆餅的模子
# 物件 == 房子 == 車子 == 紅豆餅
class MyClass:
    def __init__(self):  # 建構方法（前後各兩條底線）
        self.text = "ABC"  # 屬性

    def clear(self):  # 方法
        self.text = ""


# 建構方法：在物件建立時，會自動執行一次
A = MyClass()  # 由類別建立物件（房子、車子、紅豆餅）

# 取值
print(f"text={A.text}")

# 修改
A.text = "DEF"
print(f"text={A.text}")

# 使用方法
A.clear()
print(f"text={A.text}")
