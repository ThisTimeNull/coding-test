def solution(phone_book):
    phone_set = set(phone_book)
    
    for num in phone_book:
        for i in range(1, len(num)):
            prefix = num[:i]
            
            if prefix in phone_set:
                return False # 접두어를 찾은 경우
    
    return True # 끝까지 접두어를 발견하지 못한 경우