import heapq

def clean(heap, alive):
    while heap and (heap[0][1] not in alive):
        heapq.heappop(heap)

def solution(operations):
    min_heap, max_heap = [], []
    alive = set()
    
    for i, operation in enumerate(operations):
        op, n = operation.split()
        n = int(n)
        
        if op == 'I':
            heapq.heappush(min_heap, (n, i))
            heapq.heappush(max_heap, (-n, i))
            alive.add(i)
        else:
            if n == 1:
                clean(max_heap, alive) # 이미 나간 사람은 목록에서 미리 제거
                if max_heap:
                    alive.remove(heapq.heappop(max_heap)[1]) # 아직 남은 사람이 있으면 제거
            else:
                clean(min_heap, alive) # 이미 나간 사람은 목록에서 미리 제거
                if min_heap:
                    alive.remove(heapq.heappop(min_heap)[1]) # 아직 남은 사람이 있으면 제거
                    
    clean(min_heap, alive)
    clean(max_heap, alive)
    
    if not alive:
        return [0,0]
    
    return [-max_heap[0][0], min_heap[0][0]]