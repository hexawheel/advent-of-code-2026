import time

file = open(r"inputs\day2.txt")
prog = file.read()
file.close()

pattern = "roygbv" # Boards of Canada
index = 0
previous = 0

def waypoint(robot):
    return pattern[robot % 6]

for step in prog:
    while step != waypoint(index) or index == previous:
        index += 1
    previous = index
print(index)