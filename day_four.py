


data = []
line = input()
result = []
s = ""



while line:
    s += line
    data.append(line)
    line = input()

print(data)
print(s)

def can_repeat(barcode,r):
    # Create array to map index to chars
    slots = [None] * r


    for i in range(len(barcode)):
        slot = i % r

        #continue if illegible char
        if barcode[i] == "?": continue

        #add char mapping to slots for first character that accesses this index in slot
        if slots[slot] is None:
            slots[slot] = barcode[i]

        #Compare against whats already in there
        elif slots[slot] != barcode[i]:
            return False

    return True



def matching_substring(s1, s2):
    for j in range(len(s1)):
        print(f"s1 is currently at {s1[j]} and s2 is currently at {s2[j]}")
        if s1[j] != s2[j] and s1[j] != "?" and s2[j] != "?":
            return False
    return True

#Helper function to find smallest repeating subsequence
def smallest_substring(barcode):
    r = 1
    while r <= len(barcode):

        if can_repeat(barcode,r):
            result.append(r)
            break




        r += 1
    return r

#loop through all barcodes
for i in range(len(data)):

    print(smallest_substring(data[i]))


#Answer for part one
print(sum(result))
#Answer for part two
print(smallest_substring(s))


