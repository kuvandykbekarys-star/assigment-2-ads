def sortStack(stack):
    temp = []
    while stack:
        cur = stack.pop()
        while temp and temp[-1] < cur:
            stack.append(temp.pop())
        temp.append(cur)
    return temp

print(sortStack([3, 1, 4, 2]))