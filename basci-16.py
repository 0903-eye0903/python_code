#10到20之間的數字是否為質數
for num in range(10,21):
    print(f"num={num}")
    for i in range(2,num):
        print(f"i={i}")
print(".......")   
##################################################   
for num in range(10,21):
    print(f"num={num}")
    for i in range(2,num):
        if num%i==0:
            j=num/i
            print(f"{num}等於{i}*{j:.0f}")
            break
    else:
            print(f"{num}是一個質數")
print(".....................")
##################################################   
for num in range(10,21):
    print(f"num={num}")
    for i in range(2,int(num/2)+1):
        if num%i==0:
            j=num/i
            print(f"{num}等於{i}*{j:.0f}")
            break
    else:
            print(f"{num}是一個質數")
print(".....................")
##################################################   
for num in range(10,21):
    print(f"num={num}")
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            j=num//i
            print(f"{num}等於{i}*{j:.0f}")
            break
    else:
            print(f"{num}是一個質數")
print(".....................")