wait = int(input("Enter the waiting visitor"))
open = int(input())
if wait>10 and open<1:
    print("Open another counter")
    print("Call a superviser")    
elif wait>10:
    print("Open another counter")
elif open<1:
    print("Call a superviser")
else:
    print("No action")