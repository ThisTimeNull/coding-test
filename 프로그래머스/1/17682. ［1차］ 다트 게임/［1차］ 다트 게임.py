def solution(dartResult):
    stack = []
    
    for i, c in enumerate(dartResult):
        if c.isdigit():
            if c == '0' and i > 0 and dartResult[i-1].isdigit():
                stack[-1] = 10
            else:
                stack.append(int(c))
        elif c == 'D':
            stack[-1] = stack[-1] ** 2
        elif c == 'T':
            stack[-1] = stack[-1] ** 3
        elif c == '#':
            stack[-1] = -(stack[-1])
        elif c == '*':
            if len(stack) == 1:
                stack[-1] = stack[-1] * 2
            else:
                stack[-1] = stack[-1] * 2
                stack[-2] = stack[-2] * 2
    
    return sum(stack)