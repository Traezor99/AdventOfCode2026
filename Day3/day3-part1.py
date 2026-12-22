def getSquareCount(treesMap, i, j):
        line = treesMap[i]
        if j + 1 >= len(line):
            return False

        squareCount = 0
        for k in range(j + 1, len(line)):
            if line[k] == '#':
                gap = k - j
                if i + gap < len(treesMap) and treesMap[i + gap][j] == '#' and treesMap[i + gap][k] == '#':
                    print(f"Found square at ({i}, {j}) with gap {gap}")
                    squareCount += 1
        return squareCount

with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2026\\Day3\\Input.txt", mode="r") as file:
    treesMap = []
    
    for fileLine in file:
        line = fileLine.strip()
        treesMap.append(line)

    squareCount = 0
    for i in range(len(treesMap)):
        for j in range(len(treesMap[i])):
            char = treesMap[i][j]

            if char == '#':
                squareCount += getSquareCount(treesMap, i, j)

    print(squareCount)