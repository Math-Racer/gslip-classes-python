fileHandle = None
try:
    fileHandle = open("students.txt", "r")
    lines = fileHandle.read()
    print(lines)
except FileNotFoundError as e:
    print("File not found.")
finally:
    if fileHandle is not None:
        fileHandle.close()
        print("closed the file")