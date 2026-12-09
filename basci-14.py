# 1. String (字串)
print("........1.......")
for letter in "python":
    print(f"Current Letter: {letter}")

# 2. List (串列)
print("........2.......")
fruits = ['banana', 'apple', 'mango']
for f in fruits:
    print(f"Current Fruit: {f}")

# 3. Dict (字典)
print("........3.......")
dict_data = {'banana': 20, 'apple': 50, 'mango': 30}
for name, num in dict_data.items():
    print(f"{name}數量為{num}")

######################################################
# 4. Dict 轉 List
print(".......4.........")
list_data = []
for name, num in dict_data.items():
    list_data.append(name)
    list_data.append(num)

print(list_data)
print("######")
print(list_data)

# 5. List 內有多個 Dict
print(".......5.........")
itemes = [
    {'name': 'bill', 'score': 60},
    {'name': 'Mary', 'score': 90},
]
print(itemes)
print("####")
for item in itemes:
    print(f"name={item['name']} score={item['score']}")

###################################################
# 必須先建立 items 串列，後面的迴圈才找得到資料
items = [
    {'name': 'bill', 'score': 60},
    {'name': 'mary', 'score': 90}
]

#使用for in，當list內為dict，item為call by reference不是call by value
print(".........7.........")
#call by value
list_data1 = [1,2,3,4]
for e in list_data1:
    e=e+10
print(list_data1)

#call by reference
#item為字典的引用，指向記憶體位置
for item in items:
    
    item["score"]=item["score"]+10 #item 是 items 列表中的每個字典的引用（reference），而不是複製（copy）
print(items)
