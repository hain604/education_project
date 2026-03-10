#20260307 하늘소 교육과정 구현 문제4

#원소 수와 바꿔치기 횟수 입력받기
n, k = map(int, input().split())

#배열 A와 배열 B를 입력받고 리스트에 각각 저장
A = list(map(int, input().split()))
B = list(map(int, input().split()))

#sort를 활용해서 A는 오름차순으로, B는 내림차순으로 정렬 (tim sort)
A.sort()
B.sort(reverse=True)

#A의 원소와 B의 원소를 비교해서 B가 크면 교환, 작으면 중단
for i in range(k):
    if A[i] < B[i]:
        A[i], B[i] = B[i], A[i]
    else:
        break

print(sum(A))