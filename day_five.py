

instructions = ["[*9]" ,"[bksp]", "[1->9]", "[9]", "[0->6]", "[*8]", "[2]", "[/3]", "[oct]"]
instructions_combinations = []
instructions_results = [0] * len(instructions)
res = set()
res.add(0)

res_p2 = set()
#adding starting number to set -> 0
res_p2.add(0)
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


#Second approach for part 1 - apply each button 3 times
for _ in range(3):
    current_result = set()
    for num in res:
        for instruction in instructions:
            result = function_parser(num, instruction)
            current_result.add(result)

    res = current_result

print(sum(res))

seen = set()
seen.add(0)

#Solution for part 2 -> return sum of digits <= 4
while res_p2:
    current_result = set()
    for num in res_p2:
        for instruction in instructions:
            result = function_parser(num, instruction)
            if result not in seen and result < 10000:
                current_result.add(result)
                seen.add(result)

    res_p2 = current_result


print(sum(seen))
