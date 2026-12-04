def solution(arr):
    answer = []
    
    for num in arr:
        # answer의 개수가 0이 아니면서 마지막 숫자가 num가 동일하다면 다음으로 넘어가기
        if len(answer) != 0 and answer[-1] == num:
            continue
        answer.append(num)
    
    return answer