import time

file = open(r"inputs\day2.txt")
prog = file.read()
file.close()

pattern = "roygbv" # Boards of Canada
def waypoint(robot):
    return pattern[robot % 6]

index = 0
previous = 0

counts = [0, 0, 0, 0, 0, 0]
for ins in prog: counts[pattern.find(ins)] += 1
prog = list(prog) # item assignment

for _ in range(len(prog)):
    see = waypoint(index)
    check = pattern.find(see)
    while counts[check] == 0:
        check -= 1
    next = pattern[check]
    counts[check] -= 1
    if see == next: index += 6
    else:
        while waypoint(index) != next:
            index += 1
print(index)