x = [1, 3, 2, "Ali", 21]
i = 0
while i < len(x):
    i += 1
    if x[i - 1] == "Ali":
        continue
    print(x[i - 1])