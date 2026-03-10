#20260307 하늘소 교육과정 구현 문제1

#시작점 세팅
x=1
y=1

#딕셔너리로 이동을 좌표 숫자로 저장
move_type = {
    'L': (0,-1),
    'R': (0,1),
    'U': (-1,0),
    'D': (1,0)
}

#입력받기
N=int(input())
moves = input().split()

#입력한 갯수만큼 반복, 입력된 알파벳을 키로 변화값 가져온 후 계산
for move in moves:
    dx, dy = move_type[move]
    nx = x + dx
    ny = y + dy
    
#구역을 넘어가지 않았을 때만 계산
    if 1 <= nx <= N and 1 <= ny <= N:
        x = nx
        y = ny

#최종 좌표 출력
print(x, y)
