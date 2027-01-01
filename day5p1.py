def replace_all(tgt, old, new):
    out = ""
    ranges = []
    for i in range(len(tgt)-len(old)+(len(tgt)<=2)):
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

def every_combo(items):
    combos = []
    for item in items:
        combos.append(tuple([item])) # (this)
        for i in range(len(items)):
            combos.append((item, item, items[i])) # (this, this, other)
            combos.append((item, items[i])) # (this, other)
            for i2 in range(len(items)):
                combos.append((item, items[i], items[i2])) # (this, other, other)
    return combos
file = open(r"inputs\day5.txt", 'r')
# file = open(r"examples\day5.txt", 'r')
data = [x[1:-1] for x in file.read().split(' ')]
file.close()

found = {0}

for combo in every_combo(data):
    buttons = combo
    disp = "0"
    for b in buttons:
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
    if not(int(disp) in found):
        # print(disp+": "+' '.join(['['+x+']' for x in combo]))
        found.add(int(disp))
print(sum(found))