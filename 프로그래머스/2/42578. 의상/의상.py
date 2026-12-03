def solution(clothes):
    # 해시 구조로 변환
    hash_cnt = {}
    for _, cloth_type in clothes:
        hash_cnt[cloth_type] = hash_cnt.get(cloth_type, 0) + 1
    
    # 계산식
    answer = 1
    for v in hash_cnt.values():
        answer *= (v + 1)
    answer -= 1
    
    return answer