from collections import deque

numbs = input("Type the numbers with spaces in between: ")

stack = deque()

for numb in numbs.split(" "):
    stack.append(numb)

print(stack)

for numb in numbs.split(" "):
    if numb == " ":
        continue
    timestwo = stack.pop()
    print(int(timestwo) * 2)
    print(stack)