# 12. Graph

> 먼저 끝낼 트랙: 11 Backtracking

## 개념 요약

### 무엇이고 언제 쓰나

그래프는 점(노드)과 선(간선)의 모음이다. 트리는 순환이 없는 그래프의 특수한 경우이므로, Binary Tree 트랙의 DFS·BFS를 그대로 쓰되 **방문 표시(visited)**만 추가하면 된다.

- **BFS**: 가중치가 없을 때 최단 거리(몇 번 만에 도착?), 여러 출발점에서 동시에 퍼지기(썩은 오렌지)
- **DFS**: 연결된 덩어리 세기(섬 개수), 경로 존재 여부
- **위상 정렬(Topological Sort)**: 선수 과목 순서, 순환 여부 → 진입 차수(in-degree) 0인 것부터 큐에
- **Union-Find(Disjoint Set)**: "같은 그룹인가?"를 빠르게, 사이클을 만드는 간선 찾기

### 패턴을 알아보는 신호

- 격자(2차원 배열)에서 상하좌우 이동 → 격자를 그래프로 보고 BFS/DFS
- "최소 몇 번/몇 단계" + 가중치 없음 → BFS
- "순서를 정할 수 있나", "선수 조건" → 위상 정렬
- "연결 요소 개수", "중복된 연결", "같은 그룹 합치기" → Union-Find

### 템플릿

```python
from collections import deque


def bfs_grid(grid: list[list[int]], start: tuple[int, int]) -> dict[tuple[int, int], int]:
    rows, cols = len(grid), len(grid[0])
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1     # 큐에 넣을 때 방문 표시
                q.append((nr, nc))
    return dist


class UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # 경로 압축(한 칸 건너뛰기)
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False          # 이미 같은 그룹 → 이 간선은 사이클을 만든다
        self.parent[ra] = rb
        return True
```

### 비유

BFS는 **잔잔한 물에 돌을 던졌을 때 퍼지는 물결**(가까운 곳부터 한 겹씩), Union-Find는 **친구 그룹 묶기**(각 그룹의 대표 한 명만 기억하고, 두 그룹이 친구가 되면 대표를 하나로 합친다)다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | 직접 구현 | G |  | 대체: Number of Connected Components in an Undirected Graph · DFS 말고 find/union을 직접 구현해서 풀기 |
| ⬜ | 733 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | 대표 | G | 재 |  |
| ⬜ | 997 | [Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/) | Easy |  |  |  |
| ⬜ | 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Easy |  |  |  |
| ⬜ | 463 | [Island Perimeter](https://leetcode.com/problems/island-perimeter/) | Easy |  |  |  |
| ⬜ | 1791 | [Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) | Easy |  |  |  |
| ⬜ | 2923 | [Find Champion I](https://leetcode.com/problems/find-champion-i/) | Easy |  |  |  |
| ⬜ | 1436 | [Destination City](https://leetcode.com/problems/destination-city/) | Easy 예비 |  |  |  |
| ⬜ | 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | G |  |  |
| ⬜ | 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | G |  |  |
| ⬜ | 542 | [01 Matrix](https://leetcode.com/problems/01-matrix/) | Medium | G |  |  |
| ⬜ | 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | G |  |  |
| ⬜ | 1926 | [Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) | Medium | G |  | 대체: Shortest Path to Get Food |
| ⬜ | 752 | [Open the Lock](https://leetcode.com/problems/open-the-lock/) | Medium | G |  | 대체: Minimum Knight Moves |
| ⬜ | 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | G |  |  |
| ⬜ | 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | G |  |  |
| ⬜ | 310 | [Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) | Medium | G |  |  |
| ⬜ | 684 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | G |  | 대체: Graph Valid Tree |
| ⬜ | 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium 예비 |  |  |  |
| ⬜ | 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium 예비 |  |  |  |
| ⬜ | 1462 | [Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | Medium 예비 |  |  |  |
| ⬜ | 399 | [Evaluate Division](https://leetcode.com/problems/evaluate-division/) | Medium 예비 |  |  |  |
| ⬜ | 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | G |  |  |
| ⬜ | 815 | [Bus Routes](https://leetcode.com/problems/bus-routes/) | Hard | G |  |  |
| ⬜ | 2392 | [Build a Matrix With Conditions](https://leetcode.com/problems/build-a-matrix-with-conditions/) | Hard | G |  | 대체: Alien Dictionary |
| ⬜ | 2360 | [Longest Cycle in a Graph](https://leetcode.com/problems/longest-cycle-in-a-graph/) | Hard 예비 |  |  |  |
| ⬜ | 1368 | [Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) | Hard 예비 |  |  |  |
| ⬜ | 847 | [Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes/) | Hard 예비 |  |  |  |
