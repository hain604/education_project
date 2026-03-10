#20260307 하늘소 교육과정 구현 문제3

from collections import deque

#범위 지정
n, m = map(int, input().split())

#maze 리스트를 만들어서 입력값을 저장
maze = []
for _ in range(n):
    row = input()
    maze.append(list(map(int, row)))

dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]

#BFS구현
def bfs(x, y):
    #자료구조 중 큐를 사용
    queue = deque()
    #큐에 시작 값을 추가
    queue.append((x, y))
    
    #큐에 자료가 빌 때까지 반복
    while queue:
        #큐에 제일 먼저 들어간 자료를 빼서
        x, y = queue.popleft()
        
        #상하좌우로 4번 반복해서 탐색
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            
            #이동할 수 없는 칸일 때
            if nx < 0 or ny < 0 or nx >= n or ny >= m:
                continue
            
            #괴물이 있는 칸일 때
            if maze[nx][ny] == 0:
                continue
            
            #이동할 수 있는 칸일 때 인접한 칸을 큐에 넣기
            if maze[nx][ny] == 1:
                maze[nx][ny] = maze[x][y] + 1
                queue.append((nx, ny))

bfs(0,0)

print(maze[n-1][m-1])