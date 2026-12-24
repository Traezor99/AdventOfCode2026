import re

def printer(instructions, length):
    output = ""

    index = 0
    for i in range(length):
        if index >= len(instructions):
            index = 0

        output += instructions[index]
        index += 1
    return output

def verify(pattern, instructions, length):
    output = printer(instructions, length)
    match = re.search(pattern, output)
    if match:
        return True
    return False

def find_match(pattern, instructions, uniqueValues, relevantIndexes, length):    
    if len(relevantIndexes) == 0:
        return verify(pattern, instructions, length)
    if len(relevantIndexes) == 1:
        for value in uniqueValues:
            instructions[relevantIndexes[0]] = value
            if verify(pattern, instructions, len(line)):
                return True
        return False

    for value in uniqueValues:
        instructions[relevantIndexes[-1]] = value
        if find_match(pattern, instructions, uniqueValues, [i for i in relevantIndexes if i < relevantIndexes[-1]], length):
            return True
    return False

with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2026\\Day4\\Input.txt", mode="r") as file:    
    totalInstructions = 0
    for fileLine in file:
        line = fileLine.strip()

        if line.replace("?", "") == "":
            totalInstructions += 1
            continue

        pattern = "^" + line.replace("?", ".") + "$"
        questionIndexes = [i for i, char in enumerate(line) if char == "?"]
        uniqueValues = [char for _, char in enumerate(line) if char != "?"]

        instructions = []
        verified = False
        for i in range(len(line)):       
            if line[i] == "?":
                instructions.append(uniqueValues[0])
            else:
                instructions.append(line[i])

            relevantIndexes = [i for i in questionIndexes if i < len(instructions)]
            verified = find_match(pattern, instructions, uniqueValues, relevantIndexes, len(line))

            if verified:
                print(f"Match found for line: {line} with pattern: {pattern}, instructions: {instructions}")
                totalInstructions += len(instructions)
                break
            else:
                print(f"No match found for line: {line} with pattern: {pattern}, instructions: {instructions}")            

    print(totalInstructions)

