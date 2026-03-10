#20260308 하늘소 교육과정 구현 문제6

n = int(input())

#피보나치 값을 저장할 리스트 만들어놓기
d = [0] * 91

def fibo(x):
    #0이면 0
    if x == 0:
        return 0
    
    #1이면 1
    if x == 1:
        return 1
    
    #저장된 값이 0이 아니면 그대로 사용(이미 계산됨)
    if d[x] != 0:
        return d[x]
    
    #계산되지 않은 값은 계산해서 return
    d[x] = fibo(x-1) + fibo(x-2)
    return d[x]

#최종 결과값 출력!
print(fibo(n))