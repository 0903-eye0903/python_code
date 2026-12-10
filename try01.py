try:
    pwd = int(input("請輸入密碼："))
    print("輸入成功，密碼為：", pwd)
except ValueError:
    print("輸入錯誤！密碼只能是純數字。")

