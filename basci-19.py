#input 0 output 0
def test():
    print("............xxxxx")

def f1(x):
    return (x**2 + x + 1)

def f2(x, y):                
    return (x**2 + y**2 + 1) 

def f3(begin, end):
    total = 0
    for i in range(begin, end+1):
        total += i
    return total  # <--- 這裡原本縮排在 for 裡面，已幫你往左退一格對齊 for

#input 2 output4
def operation1(x, y):
    mul = x * y
    add = x + y
    minus = x - y
    div = x / y
    return [mul, add, minus, div]

#input 2 output4
def operation2(x, y):  # <--- 這裡原本寫成 operation1，已改成 operation2
    mul = x * y
    add = x + y
    minus = x - y
    div = x / y
    return mul, add, minus, div

######################
#使用
test()
test()

num1 = f1(2)                 
print(f"num1={num1}")

num2 = f2(2, 3)              
print(f"num2={num2}")

num3 = f2(1, 5)              
print(f"num3={num3}")

print(".......1.......")
list_num = operation1(2, 3)
for value in list_num:
    print(value)
    
print("........1........")
list_num = operation1(2, 3)
print(f"mul={list_num[0]}")
print(f"add={list_num[1]}")
print(f"minus={list_num[2]}")
print(f"div={list_num[3]}")

print("........2........")
num_mul, num_add, num_minus, num_div = operation2(2, 3)
print(f"mul={num_mul}")
print(f"add={num_add}")
print(f"minus={num_minus}")
print(f"div={num_div}")
