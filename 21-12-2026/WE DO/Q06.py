fileHandle = open("students2.txt", "a")
try:
    fileHandle.write("\nSuresh")
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file")