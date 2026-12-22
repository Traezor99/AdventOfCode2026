with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2026\\Day2\\Input.txt", mode="r") as file:
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

    program = file.readline()
    currentIndex = 0
    distance = 0
    for char in program:
        nextIndex = waypoints.index(char)
        if nextIndex > currentIndex:
            distance += nextIndex - currentIndex
        elif nextIndex == currentIndex:
            distance += 6
        else:
            distance += 6 - currentIndex + nextIndex       
        currentIndex = nextIndex

    print(distance)