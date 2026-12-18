a = int(input("a: "))
b = int(input("b: "))
try:
    result = a/b
except ZeroDivisionError:
    print("you hve entered seocn")
else:
    print(result)
