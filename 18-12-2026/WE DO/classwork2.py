list1 = [1,2,3,4,5, 7, 9]
try:
    a = int(input("a: "))
    b = int(input("b: "))
    print(a/b)
    print(list1[3])
except ZeroDivisionError:
    print("you have entered zero")
except ValueError:
    print("enter number")
except IndexError:
    print("index eror")
else:
    print("no exception execution")
finally:
    print("executed regardless")