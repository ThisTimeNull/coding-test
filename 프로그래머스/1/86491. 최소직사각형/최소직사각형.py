# 가로의 최대 길이 x 세로의 최대 길이 = 지갑크기
# 명함의 가로 세로 길이를 바꿔(=눕혀) 지갑크기를 줄여볼 수 있음
# 모든 경우의 수를 확인해보며 적절한 x와 y 길이를 찾아내기
def solution(sizes):
    max_x = 0
    max_y = 0
    
    for x,y in sizes:
        # 가로/세로 각각 더 긴 값을 찾아낸다
        max_num = max(x,y)
        min_num = min(x,y)
        
        # max_x, max_y를 갱신한다
        max_x = max(max_x, max_num)
        max_y = max(max_y, min_num)
    
    return (max_x * max_y)