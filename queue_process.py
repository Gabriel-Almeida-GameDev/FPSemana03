from collections import deque

words = input("Type the words with spaces in between: ")

queue = deque()

for item in words.split(" "):
    queue.append(item)

print(queue)

for word in words.split(" "):
    popped = queue.pop()
    if "a" in popped:
        print(popped)