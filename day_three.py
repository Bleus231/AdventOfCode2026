


data = []
line = input()

#Reads puzzle input from terminal
while line:
    data.append(line)
    line = input()


#Find first hashtag while looping through input:

row = len(data)
col = len(data[0])
result = 0
potential_squares = set()


#Helper function to determine if 4 co-ordinates form a valid square
def valid_square(co1, co2, co3, co4):
    return co1 == "#" and co2 == "#" and co3 == "#" and co4 == "#"

#this will loop through every index
for i in range(row):
    for j in range(col):
        #for every hashtag found
        if data[i][j] == "#":
            potential_squares.add((i, j))
            #Start a search with all 4 corners starting at one until out of bounds
            step_count = 1
            rotation_num = j
            print()
            while i + step_count < row and j + step_count < col:
                top_left = data[i][j]
                top_right = data[i][j+step_count]
                bottom_left = data[i+step_count][j]
                bottom_right = data[i+step_count][j+step_count]
                if valid_square(top_left, top_right, bottom_left, bottom_right):
                    result += 1
                step_count += 1


#Segment for part two
for r1,c1 in potential_squares:
    for r2,c2 in potential_squares:
        #checking if r2,c2 is directly to right of r,c
        if not (r2 > r1 and c2 > c1):
            continue


        dr = r2-r1
        dc = c2-c1

        #Finding co-ordinates of bottom left and bottom right using dr and dc
        d = (r1 + dc,c1 - dr)
        c = (r2 + dc,c2 - dr)

        #checking all co-ordinates are "#"
        if ((r1,c1) in potential_squares and (r2,c2) in potential_squares and d in potential_squares
                and c in potential_squares):
            result += 1







print(result)


