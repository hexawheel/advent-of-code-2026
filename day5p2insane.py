from tqdm import tqdm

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

def every_combo(items, count):
    if count == 0: return []
    base = []
    for _ in range(count): base.append(0)
    bases = len(items)
    combos = [[items[x] for x in base]]
    for _ in range(bases**count-1):
        base[0] += 1
        for b in range(count):
            if base[b] == bases:
                base[b] = 0
                base[b+1] += 1
            else: break
        combo = [items[x] for x in base]
        combos.append(combo)
    print(count)
    combos += every_combo(items, count-1)
    return combos

# file = open(r"inputs\day5.txt", 'r')
file = open(r"examples\day5p1.txt", 'r')
data = [x[1:-1] for x in file.read().split(' ')]
file.close()

found = {0}

# print("getting combos")
# combos = every_combo(data, len(data)*2)
count = 11
while sum(found) < 35332647:
    count += 1
    base = []
    for _ in range(count): base.append(0)
    bases = len(data)
    for _ in tqdm(range(bases**count), str(count)):
        for b in range(count):
            if base[b] == bases:
                base[b] = 0
                base[b+1] += 1
            else: break
        buttons = [data[x] for x in base]
        base[0] += 1
        display = "0"
        for b in buttons:
            disp = display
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
            if len(disp) <= 4:
                display = disp
        if not(int(display) in found):
            # print(display+": "+' '.join(['['+x+']' for x in combo]))
            found.add(int(display))
    print(sum(found))
print(sum(found))