# 가장 많이 맞힌 사람이 누구인지 배열에 담아 리턴(동점자 있을 경우 오름차순 정렬)
# 수포자 삼인방
# 문제 수는 최대 1만
# 정답이 순서대로 들어있는 배열 answers

def count(answers, person_num):
    pattern = [[1,2,3,4,5], [2,1,2,3,2,4,2,5],[3,3,1,1,2,2,4,4,5,5]]
    pattern_length = len(pattern[person_num])
    result = 0
    
    i = 0
    for answer in answers:
        if answer == pattern[person_num][i]:
            result += 1
        
        if i < pattern_length-1:
            i += 1
        else:
            i = 0
    
    return result

def solution(answers):
    answer = []
    
    counts = [0,0,0]
    for i in range(len(counts)):
        counts[i] = count(answers,i)
        
    max_count = max(counts)
    for i in range(len(counts)):
        if counts[i] == max_count:
            answer.append(i+1)
    
    return sorted(answer)