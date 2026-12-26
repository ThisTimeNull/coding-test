def solution(dartResult):
    power = {'S': 1, 'D': 2, 'T': 3}
    scores = []
    num = ''
    
    for c in dartResult:
        if c.isdigit():
            num += c
        elif c in power:
            scores.append(int(num) ** power[c])
            num = ''
        elif c == '#':
            scores[-1] *= -1
        else:
            scores[-1] *= 2
            
            if len(scores) >= 2:
                scores[-2] *= 2
    return sum(scores)