file = open(r"examples\day8p1.txt", 'r')
# file = open(r"inputs\day8.txt", 'r')
data = file.read().split('\n')
file.close()
seed = data[0].split(": ")[1]
start = int(data[1].split(": ")[1]) + 100000000000000
length = int(data[2].split(": ")[1])
stop_at = start + length
comp = seed
step = 1
while len(comp) < stop_at:
    copy = comp[step-1:step-1+step][::-1]
    comp += copy
    # print(copy)
    # print(step, comp)
    step += 1
print(comp[start-1:start+length-1])