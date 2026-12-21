def solution(numbers):
    strs = [str(n) for n in numbers]
    strs.sort(key=lambda s: s * 3, reverse=True) # 문자를 세 번 이어붙인 값을 기준으로 정렬
    
    answer = ''.join(strs)
    return '0' if answer[0] == '0' else answer