from functools import cmp_to_key

def compare(a,b):
    if int(a+b) > int(b+a):
        return -1 # a를 앞에 붙인 결과가 더 크면, a를 앞에 배치
    elif int(a+b) < int(b+a):
        return 1 # b를 앞에 붙인 결과가 더 크면, b를 앞에 배치
    else:
        return 0 # 값이 동일한 경우

# 숫자를 모두 문자열로 바꾸기
# a+b가 b+a보다 크면 a를 앞에 두기
# 모두 이어붙이기
def solution(numbers):
    # 예외처리
    if sum(numbers) == 0:
        return '0'
    
    numbers = [str(n) for n in numbers]
    return ''.join(sorted(numbers, key=cmp_to_key(compare)))