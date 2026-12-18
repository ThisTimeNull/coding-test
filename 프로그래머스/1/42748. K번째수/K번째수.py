def solution(array, commands):
    answer = []
    
    for command in commands:
        tmp_arr = array
        i,j,k = command
        
        splited_arr = tmp_arr[i-1:j]
        splited_arr.sort()
        
        answer.append(splited_arr[k-1])

    return answer