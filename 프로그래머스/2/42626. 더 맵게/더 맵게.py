import heapq

def solution(scoville, K):
    # 섞은 횟수
    answer = 0 
    # 최소힙
    heapq.heapify(scoville)
    
    while scoville[0] < K:
        if len(scoville) < 2:
            return -1
        
        first = heapq.heappop(scoville)
        second = heapq.heappop(scoville)
        result = first + (second * 2)
        
        heapq.heappush(scoville, result)
        answer += 1
    
    return answer