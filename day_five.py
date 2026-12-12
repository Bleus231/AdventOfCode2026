

instructions = ["[*9]" ,"[bksp]", "[1->9]", "[9]", "[0->6]", "[*8]", "[2]", "[/3]", "[oct]"]
instructions_combinations = []
res = set()

#Loop through all possible combinations
for i in range(len(instructions)):
    for j in range(len(instructions)):
        for k in range(len(instructions)):
            instructions_combinations.append((instructions[i],instructions[j],instructions[k]))


#Code logic

#Functions for instructions
#[A] - append number to current number
def append_number(num,instruction):
    if num == 0:
        return int(instruction)
    else:
        num_string = str(num)
        s = num_string + instruction
        return int(s)

#[*A] - multiply current number by A
def multiply(num, instruction_num):
    if num == 0:
        return 0
    else:
        return int(num * instruction_num)

#[/A] - divide (floored) number by A
def divide(num,instruction):
    instruction = instruction.strip("/")
    instruction_num = int(instruction)
    return int(num) // instruction_num

#[A-B] - replace all instances of A with B
def replace(num,instruction):


    a = instruction[0]
    b = instruction[-1]
    num_string = str(num)
    final_string = ""

    for i in range(len(num_string)):
        c = num_string[i]

        #replace current char with instruction
        if c == a:
            final_string += b
        else:
            final_string += c

    return int(final_string)

#[oct] - replace digits with octal value instead
def octal(num):
    num_int = int(num)
    num_octal = format(num_int,'o') #Converts num to octal and formats it correctly removing Oo prefix
    format
    return int(num_octal)

#[bksp] - removes right most digit of displayed value
def bksp(num):

    num_string = str(num)

    if len(num_string) <= 1:
        return 0

    return int(num_string[:len(num_string) - 1])

#function to parse instruction
def function_parser(num,instruction):
    instruction = instruction.strip("[]")
    length = len(instruction)

    #case for appending
    if length == 1:
        return append_number(num,instruction)

    #multiply case
    elif "*" in instruction:
        instruction = instruction.strip("*")
        instruction_int = int(instruction)
        return multiply(num,instruction_int)

    #Division case
    elif instruction.startswith("/"):
        return divide(num,instruction)

    #case for octal function
    elif instruction.startswith("o"):

        return octal(num)

    #case for bksp
    elif instruction.startswith("b"):
        return bksp(num)

    else:
        return replace(num, instruction)

#loop through every combination:
for combination in instructions_combinations:
    a,b,c = combination

    result = function_parser(0,a)
    result = function_parser(result,b)
    result = function_parser(result,c)
    #print(f"Result is {result} with type {type(result)}")
    if isinstance(result,str):
        print("Type is str!")
        print(a,b,c)


    res.add(result)


print(sum(res))







