with open("my_sort.txt", "r") as file:
    data = file.read()
    words = data.split() #cut space
    print("Total words:", len(words))
    