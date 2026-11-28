with open("my_sort.txt", "r") as file:
    for line in  file:
        line = line.strip()
        print(line, "-", len(line))
        