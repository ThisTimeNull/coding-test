# 1,2,10,12 순서
# 파일명에 포함된 숫자를 반영한 정렬 기능 구현
# 파일명 : head, number, tail 세 부분 구성
# head 기준 사전순 정렬(대소문자 구분 X)
# number를 숫자 순 정렬 :  9 < 10 < 0011 < 012 < 13 < 014 순
# head,number가 동일하면 원래 입력에 주어진 순서 유지(=기존 인덱스 우선순위 유지)
def solution(files):
    result = []
    
    # 정렬 로직
    for priority,file in enumerate(files):
        file = file.lower()
        i = 0
        
        # 숫자가 처음 등장하는 인덱스 찾기
        for k in range(len(file)):
            if file[k].isdigit():
                i = k
                break
                
        j = min(i+5, len(file))
        # 숫자 이후 처음 문자 등장하는 인덱스 찾기(숫자는 최대 99999)
        for k in range(i+1, j):
            if not file[k].isdigit():
                j = k
                break
    
        HEAD = file[:i]
        NUMBER = int(file[i:j])
        TAIL = file[j:]
        
        result.append([HEAD,NUMBER,priority,TAIL])
        
    # 전체 정렬
    result.sort()
    # 리턴값으로 정리
    for i in range(len(result)):
        result[i] = files[result[i][2]]

    return result