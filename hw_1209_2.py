def c_to_f(c):
    f = c * 1.8 + 32
    return f
celsius = float(input("請輸入攝氏溫度："))
fahrenheit = c_to_f(celsius)

print(f"攝氏 {celsius} 度等於華氏 {fahrenheit:.1f} 度")
