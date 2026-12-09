print(".......1.......")
for num in range(1,11):
    if(num==3):
        break #結束這層迴
    print(num)
    ###############################
print(".......2.......")
for num in range(1,11):
    if(num==3):
        continue #跳過這一次迴圈，繼續執行下一次
    print(num)