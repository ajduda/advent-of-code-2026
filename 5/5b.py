file = 'test.txt'
file = 'input.txt'

def press(number,token):
    if token[0] == "*":  # mul
        number *= int(token[1])
    elif token[0] == "/":  # div
        number //= int(token[1])
    elif token[0] == "o":  # octal
        number = int(oct(number)[2:])
    elif token[0] == 'b':  # backspace
        number //= 10
    elif "->" in token:
        s = str(number)
        l,r = token.split("->")
        i = 0
        while i < len(s):
            if s[i] == l:
                s = s[:i] + r + s[i+1:]
            i += 1
        number = int(s)
    else:
        number = number * 10 + int(token)

    return number

with open(file) as inp:
    z = inp.read()
    z = z.strip()

ans = 0

tokens = []

for line in z.split('\n'):
    for token in line.split(' '):
        tokens.append(token[1:-1])

toTest = {0}
possible = {0}
tested = set()

while len(toTest) > 0:
    nextTests = set()
    for number in toTest:
        tested.add(number)
        for token in tokens:
            newNumber = press(number,token)
            if newNumber < 10000:
                possible.add(newNumber)
                if newNumber not in tested:
                    nextTests.add(newNumber)
    toTest = nextTests

print(sum(list(possible)))