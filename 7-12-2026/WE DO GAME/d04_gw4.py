# for i in range(184):
#     print("-",end='')

print("  ","-"*180, "  ")
counter = 100
for i in range(1, 10):
    print('  ',end='')
    print("|",end='')
    for i in range(10):
        print(f"{counter:02d}", end="")
        print(" "*9, end="")
        counter -= 1
    print(" "*9,end='')
    print("|",end='')  
    print(" "*23,end='')   
    print("|",end='')   
    print(" "*24,end='')    
    print("|",end='')
    print('  ',end='')
print("  ","-"*180, "  ")