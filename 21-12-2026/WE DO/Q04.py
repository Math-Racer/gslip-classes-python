fileHandle = open("students1.txt", "w")
try:
    fileHandle.write("Arul")
    fileHandle.write("\nKumar")
    fileHandle.write("\nRavi")
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file")