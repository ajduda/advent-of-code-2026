file = 'test.txt'
file = 'input.txt'


def valid(line,code):
    i = 0
    while i < len(line):
        if line[i] == "?" or line[i] == code[i%len(code)]:
            i += 1
        else:
            keeps = (i >= len(code))
            return (False,keeps)
    return (True,True)

with open(file) as inp:
    z = inp.read()
    z = z.strip()

ans = 0
COLORS = "roygbv"



for line in z.split('\n'):
    oldCodes = [""]
    nextCodes = []
    done = False
    while not done:
        for code in oldCodes:
            for color in COLORS:
                newCode = code + color
                (works,keeps) = valid(line,newCode)
                if works:
                    #print(f"{line} : {newCode}")
                    ans += len(newCode)
                    done = True
                if done:
                    break
                if keeps:
                    nextCodes.append(newCode)
            if done:
                break
            oldCodes = nextCodes

print(ans)