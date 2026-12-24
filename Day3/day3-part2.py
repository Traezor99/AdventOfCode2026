def getSquareCount(treesMap, y, x):
        line = treesMap[y]
        if x + 1 >= len(line):
            return 0

        squareCount = 0
        for nextX in range(x + 1, len(line)):
            gap = nextX - x
            for rotateAmount in range(gap):
                if y + gap >= len(treesMap):
                    break

                topLeft = treesMap[y][x + rotateAmount]
                topRight = treesMap[y + rotateAmount][nextX]
                bottomLeft = treesMap[y + gap - rotateAmount][x]
                bottomRight = treesMap[y + gap][nextX - rotateAmount]
                
                if topLeft == '#' and topRight == '#' and bottomLeft == '#' and bottomRight == '#':
                    print(f"Found square with top left corner based on ({y}, {x}) with gap {gap} and rotateAmount {rotateAmount}")
                    squareCount += 1
        return squareCount

with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2026\\Day3\\Input.txt", mode="r") as file:
    treesMap = []
    
    for fileLine in file:
        line = fileLine.strip()
        treesMap.append(line)

    squareCount = 0
    for y in range(len(treesMap)):
        for x in range(len(treesMap[y])):
            squareCount += getSquareCount(treesMap, y, x)

    print(squareCount)