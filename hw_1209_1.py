def cal(start, end):
    if start > end:
        start, end = end, start   
    total_sum = 0     
    total_product = 1  
    for i in range(start, end + 1):
        total_sum += i
        total_product *= i
        
    return total_sum, total_product
s = int(input("請輸入起始值："))
e = int(input("請輸入終止值："))

ans_sum, ans_prod = cal(s, e)
print(f"{s} 到 {e} 的累加值為：{ans_sum}")
print(f"{s} 到 {e} 的乘積值為：{ans_prod}")
