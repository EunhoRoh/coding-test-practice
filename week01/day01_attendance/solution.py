def solution(attendance):
    # 여기에 코드를 작성하세요
    best = 0
    now = 0
    for i in attendance:
        if i == 1:
            now += 1
            best = max(now, best)
        elif i ==0:
            now =0
        
        
    answer = best
    return answer
