def solution(nums):
    answer = 0
    
    hash_changed = {} # 해시구조로 변경
    for n in nums:
        hash_changed[n] = hash_changed.get(n,0) + 1 # 해당 폰켓몬 마리 수 + 1

    cnt = hash_changed.values()
    answer = (len(cnt) if len(cnt) <= (len(nums) // 2) else (len(nums) / 2))
    
    return answer