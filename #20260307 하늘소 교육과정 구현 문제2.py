#20260307 하늘소 교육과정 구현 문제2

#범위 값 입력받기 map(함수, 리스트): 여러 값에 같은 함수를 한 번에 적용
n, m = map(int, input().split())

#입력 값을 2차원 배열 리스트로 저장]
graph = []
for i in range(n):
    graph.append(list(map(int, input())))

#탐색 칸 상하좌우 이동을 위한 변화량
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

#DFS함수 구현
def dfs(x, y):

    #범위 밖이면 종료
    if x < 0 or x >= n or y < 0 or y >= m:
        return
    
    #값이 0이면 1로 바꾸어서 탐색이 완료됨을 표시
    if graph[x][y] == 0:
        graph[x][y] = 1

        #상하좌우 4개의 방향을 다시 탐색
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            dfs(nx, ny)
        return True

result = 0

#모두 탐색해야하니까 for문 중첩시켜서 dfs탐색 실행 후 완료했다면 카운트 추가
for i in range(n):
    for j in range(m):
        if dfs(i, j):
            result += 1

print(result)