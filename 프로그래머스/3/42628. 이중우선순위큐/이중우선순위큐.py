# 우선 최소힙 & 최대힙 필요
# I 숫자 => 두 힙(최대/최소) 모두 값 추가
# D 1 => 최대힙에서 값을 제거 & 최소힙에서 값 제거할 수 있도록 제거할 값 보관
# D -1 => 최소힙에서 값을 제거 & 최대힙에서 값 제거 가능하도록 제거할 값 보관
import heapq

def clean(heap, tmp):
    while heap and (heap[0] in tmp):
        tmp.remove(heap[0])
        heapq.heappop(heap)

def solution(operations):
    min_heap, max_heap = [], []
    min_tmp, max_tmp = [], []
    
    # 명령어 연산
    for operation in operations:
        op, num = operation.split(' ')
        num = int(num)
        
        if op == 'I':
            heapq.heappush(min_heap, num)
            heapq.heappush(max_heap, -num)
        elif op == 'D':
            if num == 1:
                clean(max_heap, max_tmp)
                
                if max_heap:
                    max_num = heapq.heappop(max_heap)
                    min_tmp.append(-max_num)
            elif num == -1:
                clean(min_heap, min_tmp)
                
                if min_heap:
                    min_num = heapq.heappop(min_heap)
                    max_tmp.append(-min_num)
    
    # 결과 계산
    result = []
    clean(min_heap, min_tmp)
    clean(max_heap, max_tmp)
    
    if len(max_heap):
        result.append(-max_heap[0])
    else:
        result.append(0)

    if len(min_heap):
        result.append(min_heap[0])
    else:
        result.append(0)
    
    return result