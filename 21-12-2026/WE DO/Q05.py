fileHandle = open("students2.txt", "w")
students = ["Arul\n", "Kumar\n", "Ravi\n"]
try:
    fileHandle.writelines(students)
except:
    print("exception")
finally:
    fileHandle.close()
    print("closed the file")