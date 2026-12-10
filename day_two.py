


data = []
line = input()
max_position = 6
nums_int = []
nums_string = []
res_final = 0



while line:
    data.append(line)
    line = input()

default_waypoint = ["r","o","y","g","b","v"]
string = data[0]
def position_index(char):
    position = 0
    match char:
        case "r":
            position = 0
        case "o":
            position = 1
        case "y":
            position = 2
        case "g":
            position = 3
        case "b":
            position = 4
        case "v":
            position = 5
    return position

def index_value(index):
    char = ""
    match index:
        case 0:
            char = "r"
        case 1:
            char = "o"
        case 2:
            char = "y"
        case 3:
            char = "g"
        case 4:
            char = "b"
        case 5:
            char = "v"

    return char

def cost(start,end):

    if start >= end:
        carry = max_position - start
        res = carry + end
        #print("Carry triggered")
        return res
    else:
        return end - start

def final_cost(waypoints):
    res = 0
    current_position = "r"
    for i in range(len(waypoints)):

        hop_cost = cost(position_index(current_position), position_index(waypoints[i]))
        res += hop_cost
        current_position = waypoints[i]
        nums_int.append(cost(0,position_index(waypoints[i])))
        nums_string.append(waypoints[i])


    return res

def final_cost_int(waypoints_int):
    res = 0
    current_position_int = position_index("r")
    for i in range(len(waypoints_int)):

        hop_cost = cost(current_position_int, waypoints_int[i])
        res += hop_cost
        current_position_int = waypoints_int[i]


    return res

#Solution for part one
print(final_cost(string))

#Solution for part two
print(f"nums string is {nums_string} and as ints is {nums_int}")
nums_int.sort(reverse=True)
print(f"now sorted nums is {nums_int}")
res_part_two = 0




print(f"Rearranged waypoints is {nums_int}")
print(f"Result for part two is {final_cost_int(nums_int)}")


