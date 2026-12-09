kit = int(input("enter kits: "))
capacity = int(input("enter carton capacity: "))

print("Full capacity", kit//capacity)
print("unpacked kits", kit%capacity)