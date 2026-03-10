#20260309 하늘소 교육과정 구현 문제7

INF = int(1e9)

#회사 수와 도로 수 입력받기
n, m = map(int, input().split())

#거리를 저장할 리스트 만들기
graph = [[INF] * (n + 1) for _ in range(n + 1)]

#만든 리스트에서 자기자신은 0으로 입력
for i in range(1, n + 1):
    graph[i][i] = 0

#연결된 회사 정보를 받아서 해당 거리를 1로 바꾸기 나머지는 아직 모름!(무한대)
for _ in range(m):
    a, b = map(int, input().split())
    graph[a][b] = 1
    graph[b][a] = 1

# x와 k를 입력받기
x, k = map(int, input().split())

#특정한 노드 p를 거쳐가는 경우를 찾아서 어느게 가까운지 비교하여 바꾸기
for p in range(1, n + 1):          # 거쳐가는 노드 p
    for a in range(1, n + 1):        # 출발 노드
        for b in range(1, n + 1):    # 도착 노드
            graph[a][b] = min(graph[a][b], graph[a][p] + graph[p][b])

# 1 -> x -> k의 거리 계산
distance = graph[1][x] + graph[x][k]

# 도달 불가능하면 -1 출력하기
if distance >= INF:
    print(-1)
else:
    print(distance)