#input 0 output 0
def test():
    print("............xxxxx")

def f1(x):
    return (x**2 + x + 1)

def f2(x, y):                
    return (x**2 + y**2 + 1) 

######################
#使用
test()
test()

num1 = f1(2)                 
print(f"num1={num1}")

num2 = f2(2, 3)              
print(f"num2={num2}")

