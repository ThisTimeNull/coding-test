# 큰 순서 [6, 5, 3, 1, 0]
# 1번째 논문 인용 6 → 1편 이상이 1회 이상 → h = 1 OK
# 2번째 논문 인용 5 → 2편 이상이 2회 이상 → h = 2 OK
# 3번째 논문 인용 3 → 3편 이상이 3회 이상 → h = 3 OK
# 4번째 논문 인용 1 → 4회 이상인 논문이 4편이 안 됨 → 멈춤
def solution(citations):
    citations.sort(reverse=True)
    
    answer = 0
    for i,c in enumerate(citations):
        num = i+1
        
        if c >= num:
            answer += 1
    
    return answer