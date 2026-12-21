fileHandle = open("students3.txt", "w")
try:
    fileHandle.write("Arun\nKumar\nRavi")
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file after writing")

WriteModeHandle = open("students3.txt", "r")
try:
    lines = WriteModeHandle.read()
    print(lines)
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file after reading")