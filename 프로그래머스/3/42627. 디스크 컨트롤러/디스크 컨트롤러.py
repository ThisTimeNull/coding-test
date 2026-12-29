import heapq
from collections import deque
# 작업 데이터 = (작업 번호, 요청 시각, 소요 시간)
# 소요시간 > 작업 요청 시각 > 작업 번호 우선순위
# 우선 작업 요청들을 넣어둔 다음, 우선순위 정렬 이후 다음 작업 진행(걸리는 시간 X)
# 반환 시간 = 작업 요청 ~ 종료까지 걸린 시간
# 결과값 = 모든 작업의 반환 시간 평균의 정수 부분
def solution(jobs):
    answer = []
    jobs = deque(sorted([request, spend, num] for num,[request, spend] in enumerate(jobs)))
    waiting = [] # 최소힙
    time = 0
    
    while jobs or waiting:
        # while문으로 time보다 작은 요청 시각들(대기힙에 들어갈 작업 요청들)을 모두 waiting에 담기 : 우선순위에 맞춰 요소들 순서 바꿔담기
        while jobs and jobs[0][0] <= time:
            request, spend, num = jobs.popleft()
            heapq.heappush(waiting, [spend, request, num])
            
        if len(waiting) == 0:
            time += 1
            continue
        
        # 요청 하나 꺼내서 처리
        spend, request, num = heapq.heappop(waiting)
        
        # 처리한 요청의 소요 시간만큼 time 증가
        time += spend
            
        # 처리한 요청의 반환 시간 계산하고 answer에 담기
        answer.append((time - request))
        
    return (sum(answer) // len(answer))