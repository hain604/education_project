#20260308 하늘소 교육과정 구현 문제5

#떡 개수와 길이 입력받기
n, m = map(int, input().split())
#떡 길이 입력 받기
length = list(map(int, input().split()))

#가능한 H의 값들 범위를 지정
start = 0
end = max(length)

#start와 end가 같아지면 하나의 값으로 결정되는것이니 그때까지 반복!
while start <= end:
    #중간값을 H로 정해서 떡 길이 확인
    mid = (start + end) // 2
    total = 0
    #떡의 길이를 H(mid)값과 비교해서 크면 잘라서 total에 더하기
    for x in length:
        if x > mid:
            total += x - mid
    #m값과 비교해서 크면 덜 잘라야하므로 기준의 오른쪽에서 시작해서 끝까지 탐색
    if total >= m:
        start = mid + 1
    #작으면 더 잘라야하므로 처음부터 기준의 왼쪽까지 탐색
    else:
        end = mid - 1

#최종 값 출력
print(end)