import heapq
from collections import deque
# 대기큐, 우선순위(소요시간, 요청 시각, 번호 순), 한 번 시작하면 끝날 때까지 진행
# 리턴값 : 모든 요청 작업의 반환 시간의 평균
def solution(jobs):
    jobs = deque(sorted([[request, spend, i] for i, (request, spend) in enumerate(jobs)]))
    waiting = [] # 최소힙
    time = 0
    result = []
    
    # jobs 또는 waiting이 채워져있는한 끝나지 않음
    while jobs or waiting:
        # 우선 jobs에서 요청시각이 time보다 작을 경우 대기힙에 다 넣기
        while jobs and jobs[0][0] <= time:
            request, spend, num = jobs.popleft()
            heapq.heappush(waiting, [spend, request, num])
        # 힙에 데이터 있으면 하나 추출해서 time을 그만큼 증가시키고 결과값 저장
        if waiting:
            spend, request, num = heapq.heappop(waiting)
            time += spend
            result.append(time-request)
        else:
            # 힙에 데이터가 없으면 시간+1
            time += 1
    
    return (sum(result) // len(result))