file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

ans = 0
COLORS = "roygbv"

combined = ""

for line in z.split('\n'):
    combined += line

codeLen = 1
while codeLen < len(combined):
    valid = True
    for i in range(codeLen):
        n = i
        char = combined[n]
        while n < len(combined):
            #print(n)
            if char == "?" and combined[n] != "?":
                char = combined[n]
            elif combined[n] == "?":
                pass
            elif char != combined[n]:
                valid = False
                break
        
            n += codeLen

        if not valid:
            break
    if valid:
        break
    codeLen += 1

#print(combined[:codeLen])
print(codeLen)

