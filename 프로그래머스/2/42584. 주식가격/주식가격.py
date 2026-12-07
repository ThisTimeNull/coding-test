def solution(prices):
    answer = [0] * len(prices)
    
    for i in range(len(prices)):
        tmp = 0 # 각 숫자값의 수치가 떨어지지 않은 기간
        now_price = prices[i]
        
        for j in range(i+1, len(prices)):
            next_price = prices[j]
            
            if now_price <= next_price:
                tmp += 1
            else:
                tmp += 1
                break

        answer[i] = tmp
    
    return answer