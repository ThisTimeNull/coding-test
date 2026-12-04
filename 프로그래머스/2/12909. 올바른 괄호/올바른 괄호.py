def solution(s):
    answer = True
    stack = []
    
    for bracket in s:
        if bracket == '(':
            stack.append(bracket)
        elif len(stack) == 0:
            return False
        else:
            stack.pop()
    
    # 만약 다 순회했는데 짝이 안 맞아서 괄호가 남는다면, false
    if len(stack) != 0:
        answer = False

    return answer