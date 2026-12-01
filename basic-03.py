import math
print("1" + ".." * 10)
name = "王大明"  # str 字串型態
score = 80  # int 整數型態
average = 80.0  # 補上未定義的變數

print(type(name))
print(type(score))
print(name + "的成績為" + str(score))
print(name, score)  # 間隔預設空白、結尾換行
print("test1")
print(name, score, sep="&", end=" ")  # 間隔改為 &、結尾改為空白(不換行)
print("test2")
print(name, average, sep="&", end="\n")  # 間隔改為 &、結尾換行
print("test3")


#參數格式化:%
#%S ==> str
#%d ==> int
#%f ==> float
#%c ==> char
print("2" + ".." * 10)
print("%s的成績為%d" % (name, score))
print("PI=%f" % (math.pi))
print("PI=%10.3f"% (math.pi))  # 總長度10、小數為3，「.」也算長度的一個
print("PI=%6.0f"% (math.pi))  # 總長度6、小數為0
print("PI=%.3f"% (math.pi))  # 小數點3位

#參數格式化:format
print("3" + ".." * 10)
print("{}的成績為{}".format(name, score))
print("PI={}".format(math.pi))
print("PI={:10.3f}".format(math.pi))
print("PI={:6.0f}".format(math.pi))
print("PI={:.3f}".format(math.pi))

#f-string python3.6以上版本
print("4" + ".." * 10)
print(f"{name}的成績為{score}")
print(f"PI={math.pi}")
print(f"PI={math.pi:10.3f}")
print(f"PI={math.pi:6.0f}")
print(f"PI={math.pi:.3f}")