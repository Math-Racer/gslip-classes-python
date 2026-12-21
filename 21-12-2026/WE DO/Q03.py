fileHandle = open("students.txt", "r")
try:
    lines = fileHandle.readlines()
    print(lines)
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file")