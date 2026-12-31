file = open("student.txt", "w")

content = input("Enter content: ")

file.write(f"{content}\n")

file.close()

print("File written successfully.")