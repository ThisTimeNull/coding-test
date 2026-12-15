import heapq
from collections import deque

# 작업 소요시간이 짧음 > 요청 시각이 빠름 > 작업 번호가 작음
def solution(jobs):
    # 아직 요청 전인 작업
    yet_jobs = deque(
        sorted((request, i, spend) for i, (request,spend) in enumerate(jobs))
    )
    waiting_jobs = [] # 대기 작업(힙)
    time = 0 # 현재까지 진행된 시각
    total = 0 # 반환 시간의 합
    
    while yet_jobs or waiting_jobs:
        # 1. 요청시각이 time에 도달한 작업들은 모두 힙으로 이동
        while yet_jobs and yet_jobs[0][0] <= time:
            request, i, spend = yet_jobs.popleft()
            heapq.heappush(waiting_jobs, (spend, request, i))
            
        # 2. 기다리는 작업이 있으면 1등으로 처리
        if waiting_jobs:
            spend, request, i = heapq.heappop(waiting_jobs)
            time += spend
            total += (time - request)
        # 3. 기다리는 작업이 없으면 단순히 1초 흘려보내기
        else:
            time += 1
    
    return (total // len(jobs))