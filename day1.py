with open("input.txt", "r") as file:
    table = {}
    for number in file:
        if number.strip() in table:
            table[number.strip()] += 1
        else:
            table[number.strip()] = 0
    my_keys = sorted(table, key=table.get, reverse=False)[:3]
    my_keys = [int(x) for x in my_keys]
    print(my_keys[0]*my_keys[1]*my_keys[2])
file.close()