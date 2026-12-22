with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2026\\Day2\\Input.txt", mode="r") as file:
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    counts = dict()

    program = file.readline()
    for char in program:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1

    distance = (counts['r'] + counts['o'] + counts['g'] + counts['b'] + counts['v'] - 4) * 6 + 19
    print(distance)