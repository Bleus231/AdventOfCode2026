


data = []
line = input()
result = []

while line:
    data.append(line)
    line = input()


def matching_substring(s1, s2):
    for j in range(len(s1)):
        print(f"s1 is currently at {s1[j]} and s2 is currently at {s2[j]}")
        if s1[j] != s2[j] and s1[j] != "?" and s2[j] != "?":
            return False
    return True

#Helper function to find smallest repeating subsequence
def smallest_substring(barcode):
    r = 1
    triggered = False
    while r < len(barcode) and not triggered:
        substring = barcode[:r]
        multiply_len = (len(barcode) // len(substring)) + 1
        matching_sequence = substring * multiply_len
        print(substring)
        #loop through every character
        print(matching_substring(barcode,matching_sequence))
        if matching_substring(barcode, matching_sequence):
            result.append(len(substring))




        r += 1





#loop through all barcodes
for i in range(len(data)):
   result.append(smallest_substring(data[i]))




print(result)


