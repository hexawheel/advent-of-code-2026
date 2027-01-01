def replace_all(tgt, old, new):
    out = ""
    ranges = []
    for i in range(len(tgt)-len(old)+1): # fixed by claude
        if tgt[i:i+len(old)] == old:
            ranges.append((i, i+len(old)))
    if len(ranges) == 0:
        return tgt
    for i in range(len(ranges)):
        if i == 0:
            out += tgt[:ranges[0][0]]
        else:
            out += tgt[ranges[i-1][1]:ranges[i][0]]
        out += new
    out += tgt[ranges[-1][1]:]
    return out

file = open(r"inputs\day5.txt", 'r')
# file = open(r"examples\day5.txt", 'r')
data = [x[1:-1] for x in file.read().split(' ')]
file.close()

# ASSISTANCE RECIEVED FROM CLAUDE
# replace_all function (line 4)
# old:
#   for i in range(len(tgt)-len(old)+(len(tgt)<=2)):
# new:
#   for i in range(len(tgt)-len(old)+1):

found = {'0'}
queue = ['0']
while len(queue) > 0:
    value = queue.pop(0)
    # print("before", value)
    for i, b in enumerate(data):
        disp = value
        if len(b) == 1:
            if disp == '0': disp = b
            else: disp += b
        elif b[0] == '*':
            if disp != '0': disp = str(int(disp) * int(b[1:]))
        elif b[0] == '/':
            if disp != '0': disp = str(int(float(disp) / float(b[1:])))
        elif b.find("->") != -1:
            sp = b.split("->")
            disp = replace_all(disp, sp[0], sp[1])
        elif b == "oct":
            disp = oct(int(disp))[2:] # remove 0o
        elif b == "bksp":
            disp = disp[:-1]
            if disp == "": disp = '0'
        if (len(disp) > 4) or (disp in found):
            # print(b, disp, "is invalid")
            continue
        found.add(disp)
        queue.append(disp)
        # print("after", b, disp)
    # print(len(queue))
    # print(len(found))
    # print(len(queue))
    # sleep(5)
print(sum([int(x) for x in found]))