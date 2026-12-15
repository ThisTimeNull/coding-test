import heapq
from collections import deque

def clean(heap, memo):
    while heap and memo.get(heap[0],0) > 0:
        num = heapq.heappop(heap)
        memo[num] -= 1

def solution(operations):
    min_heap, max_heap = [], []
    min_memo, max_memo = {}, {}
    
    for op in operations:
        first, second = op.split(' ')
        
        if first == "I":
            num = int(second)
            heapq.heappush(min_heap, num)
            heapq.heappush(max_heap, -num)
        elif second == "1":
            clean(max_heap, max_memo)
            if max_heap:
                num = -(heapq.heappop(max_heap))
                min_memo[num] = min_memo.get(num, 0) + 1
        else:
            clean(min_heap, min_memo)
            if min_heap:
                num = heapq.heappop(min_heap)
                max_memo[-num] = max_memo.get(-num, 0) + 1
    
    # 마지막으로 두 힙 모두 청소
    clean(min_heap, min_memo)
    clean(max_heap, max_memo)
    
    return [-max_heap[0], min_heap[0]] if (min_heap and max_heap) else [0,0]