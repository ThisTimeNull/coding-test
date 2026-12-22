# 내림차순 정렬(그리디)
# 6,5,3,1,0 => 큰값은 무조건 이후값보다 큼
# 1편 인용, 2편 인용, 3편 인용, ... 흐름
# (6,1),(5,2),(3,3),(4,1),(5,0) => h=3 : 3번 이상 인용된 논문이 3편 이상
def solution(citations):
    citations.sort(reverse=True)
    
    answer = 0
    for i,c in enumerate(citations, 1):
        if c >= i:
            answer = i
        else:
            break

    return answer