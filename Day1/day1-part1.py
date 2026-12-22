with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2026\\Day1\\Input.txt", mode="r") as file:
    ids = dict()
    
    for fileLine in file:
        line = fileLine.strip()
        id = int(line)

        if id in ids:
            ids[id] += 1
        else:
            ids[id] = 1

    sort = sorted(ids.items(), key=lambda item: item[1], reverse=True)
    index = 0
    mult = 1
    for id, count in sort:
        mult *= id
        index += 1
        print(id, count)
        if index == 3:
            break
    print(mult)