from collections import deque

# 우선순위 숫자가 큰 값부터 실행
def solution(priorities, location):
    queue = deque(enumerate(priorities)) # (기존 인덱스, 우선순위 값)
    order = []
    
    # 대기큐 실행 로직
    while queue:
        i, p = queue.popleft()
        
        # 아직 대기 큐에 더 높은 우선순위 값이 존재하면, 대기 큐로 돌아감
        if any(p < other_p for _, other_p in queue):
            queue.append((i,p))
        else:
            # 가장 높은 우선순위가 가장 앞에 있다면, 실행 큐에 추가
            order.append(i)
            
            if i == location:
                return (len(order))