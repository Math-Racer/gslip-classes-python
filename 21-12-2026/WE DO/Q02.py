fileHandle = open("students.txt", "r")
try:
    # line1 = fileHandle.readline()
    print(fileHandle.readline())
    line2 = fileHandle.readline()
    # print(line1)
    print(line2)
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file")