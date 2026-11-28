with open ("input.txt", "r") as file:
    data = file.read()

with open ("copy.txt", "w") as file:
    file.write(data)
    
print("copy file successfully")
          