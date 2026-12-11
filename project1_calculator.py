# a simple cakculator using python
# DISCLAIMER: this calculator doesn't follow PEMDAS rule, it calculates each numbers one-by-one depending to their orders

import operator

numbers_container = []
operators_container = []

ops = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}

while True:
    numbers = (input("Enter a number: "))
    numbers_container.append(int(numbers))
    
    operators = input("Pick an operator (+, -, *, /, type 'done' if you are done): ")
    if operators == "done":
        break
    operators_container.append(operators)

result = 0
final_result = 0
num_order = 0
op_order = 0

for steps in (0, (len(numbers_container) - 2)):
    if result == 0:
        op = ops[operators_container[op_order]]
        result = op(numbers_container[num_order], numbers_container[num_order + 1])

        op_order += 1
        num_order += 2
    elif (op_order - 1) == (len(operators_container) - 1):
        break
    else:
        op = ops[operators_container[op_order]]
        result = op(result, numbers_container[num_order + 1])

        op_order += 1
        num_order += 1

final_result = round(result, 2)
print(f"The result is {str(final_result)}")