code = input("Enter the Course code ").upper()

map = {"PY":"Python","JV":"java","DB":"Databases"}

try:
    print(map[code])
except KeyError:
    print("unknown course")
