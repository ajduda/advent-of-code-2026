file = 'test.txt'
file = 'input.txt'

with open(file) as inp:
    z = inp.read()
    z = z.strip()

counts = {}

for line in z.split('\n'):
    n = int(line)
    if n in counts:
        counts[n] += 1
    else:
        counts[n] = 1

# I'm sure there's a pythony way to get the highest counts,
# but sticking them in a list and sorting based on the counts
# is easier and works too

listOfCounts = []

for n in counts:
    listOfCounts.append((counts[n],n))

listOfCounts.sort()
print(listOfCounts[-1][1]*listOfCounts[-2][1]*listOfCounts[-3][1])