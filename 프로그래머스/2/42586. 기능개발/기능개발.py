from collections import deque
import math

def solution(progresses, speeds):
    answer = []
    
    cnt_queue = deque([math.ceil((100 - progress) / speed) for progress, speed in zip(progresses, speeds)])
    while cnt_queue:
        head_cnt = cnt_queue.popleft()
        tmp_result = 1
        
        while cnt_queue and cnt_queue[0] <= head_cnt:
            cnt_queue.popleft()
            tmp_result += 1
        
        answer.append(tmp_result)
        
    return answer