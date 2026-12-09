def scope():
    global var1
    var1 =1
    var2 =2
    print(f"內部var1={var1},var2={var2}")
var1 =10
var2 =20
scope()
print(f"外部var1={var1},var2={var2}")   