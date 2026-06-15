x = int(input("ความกว้าง = "))
y = int(input("ความยาว = "))
i = 1

print("พื้นที่คือ", x * y)
if x == 1:
    print("* " * y)
elif y == 1:
    while i <= x:
        print("*")
        i += 1
else:
    print("* " * y)

    while i <= x - 2:
        print("* " + ("  " * (y - 2)) + "*")
        i += 1
        
    print("* " * y)