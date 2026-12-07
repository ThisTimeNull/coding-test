from collections import deque

def solution(bridge_length, weight, truck_weights):
    answer = 0
    bridge_queue = deque([0] * bridge_length)
    truck_queue = deque(truck_weights)
    bridge_weight_sum = 0
    
    while (len(truck_queue) != 0) or (bridge_weight_sum != 0):
        # 우선 1초 카운트
        answer += 1
        
        # 하나 빼내면서 합산 무게에서 제거
        bridge_weight_sum -= bridge_queue.popleft()
        
        # 무게가 가능하다면 트럭 하나 큐에 추가 or 0 넣기
        if truck_queue and bridge_weight_sum + truck_queue[0] <= weight:
            this_truck_weight = truck_queue.popleft()
            bridge_queue.append(this_truck_weight)
            bridge_weight_sum += this_truck_weight
        else:
            bridge_queue.append(0)
    
    return answer