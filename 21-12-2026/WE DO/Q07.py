fileHandle = open("students1.txt", "r")
try:
    lines = fileHandle.read()
    print(lines)
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file")