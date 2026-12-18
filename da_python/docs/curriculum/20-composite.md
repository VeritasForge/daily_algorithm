# 20. 조합 문제

> 먼저 끝낼 트랙: 01~18 전부

자료구조 두 개 이상을 함께 써야 풀리는 문제다. 위의 조합부터 차례로 푼다. 각 조합의 예비 문제는 본 문제에서 힌트를 봤을 때 푼다.
제목에 조합이 적혀 있으므로, 여기서는 "두 자료구조를 어떻게 연결하는가"에 집중한다. 무엇을 쓸지 스스로 알아내는 연습은 다음 파일(21)에서 한다.

## 1. Stack + Hash

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy |  |  |  |
| ⬜ | 895 | [Maximum Frequency Stack](https://leetcode.com/problems/maximum-frequency-stack/) | Hard | G |  |  |
| ⬜ | 503 | [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Medium 예비 |  |  |  |

## 2. Hash + Array

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 380 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Medium | G |  |  |
| ⬜ | 1396 | [Design Underground System](https://leetcode.com/problems/design-underground-system/) | Medium 예비 |  |  |  |

## 3. Hash + Binary Search

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 981 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Medium | G |  |  |
| ⬜ | 1146 | [Snapshot Array](https://leetcode.com/problems/snapshot-array/) | Medium 예비 |  |  |  |

## 4. Hash + Heap

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium |  |  |  |
| ⬜ | 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | G |  |  |
| ⬜ | 355 | [Design Twitter](https://leetcode.com/problems/design-twitter/) | Medium 예비 |  |  |  |

## 5. Stack + Tree

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Medium |  |  |  |
| ⬜ | 341 | [Flatten Nested List Iterator](https://leetcode.com/problems/flatten-nested-list-iterator/) | Medium 예비 |  |  |  |

## 6. Hash + Tree

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | G |  |  |
| ⬜ | 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | Medium 예비 |  |  |  |

## 7. Hash + Graph

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | G |  |  |
| ⬜ | 690 | [Employee Importance](https://leetcode.com/problems/employee-importance/) | Medium 예비 |  |  |  |

## 8. Hash + Union-Find

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 721 | [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | G | 재 |  |
| ⬜ | 1202 | [Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps/) | Medium 예비 |  |  |  |
| ⬜ | 947 | [Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/) | Medium 예비 |  |  |  |

## 9. Hash + Doubly Linked List

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | G | 재 |  |
| ⬜ | 460 | [LFU Cache](https://leetcode.com/problems/lfu-cache/) | Hard |  |  |  |
| ⬜ | 432 | [All O`one Data Structure](https://leetcode.com/problems/all-oone-data-structure/) | Hard 예비 |  |  |  |

## 10. Graph + Heap (최단 경로·최소 신장 트리)

### 개념 요약: 가중치가 있는 그래프

12 Graph의 BFS는 간선마다 비용이 같을 때만 최단 거리를 준다. 간선마다 비용(가중치)이 다르면 BFS의 큐를 **최소 힙**으로 바꾼다.

- **최단 경로(Dijkstra)**: 지금까지 알려진 거리가 가장 짧은 노드를 힙에서 꺼내 확정하고, 그 이웃의 거리를 줄일 수 있으면 줄여서 힙에 넣는다. 가중치가 음수면 쓸 수 없다. O(E log V).
- **최소 신장 트리(MST, Minimum Spanning Tree)**: 모든 노드를 가장 싼 비용으로 잇는 간선 집합. **Prim**은 이미 이은 덩어리에서 가장 싼 간선을 힙으로 골라 하나씩 붙인다. **Kruskal**은 간선을 비용순으로 정렬해 12 Graph의 Union-Find로 사이클이 안 생기는 것만 고른다.
- 신호: "가장 적은 비용/시간으로 도착", "모든 지점을 최소 비용으로 연결", "경로의 최대 높이 차를 최소로" → 힙 + 그래프

```python
import heapq


def dijkstra(graph: dict[int, list[tuple[int, int]]], src: int, n: int) -> list[float]:
    dist = [float("inf")] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                       # 이미 더 짧은 거리로 확정된 노드 (낡은 항목)
        for v, w in graph.get(u, []):
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist


def prim(n: int, cost) -> int:
    """노드 0..n-1을 잇는 최소 비용. cost(i, j)는 두 노드를 잇는 비용."""
    seen = [False] * n
    heap = [(0, 0)]
    total = 0
    while heap:
        c, u = heapq.heappop(heap)
        if seen[u]:
            continue
        seen[u] = True
        total += c
        for v in range(n):
            if not seen[v]:
                heapq.heappush(heap, (cost(u, v), v))
    return total
```

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium |  |  |  |
| ⬜ | 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | G |  |  |
| ⬜ | 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium |  |  |  |
| ⬜ | 1584 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium |  |  |  |
| ⬜ | 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard 예비 |  |  |  |
| ⬜ | 332 | [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | Hard 예비 |  |  |  |

## 11. Heap + Linked List

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | G |  |  |
| ⬜ | 378 | [Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Medium 예비 |  |  |  |

## 12. Deque + Sliding Window

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | G |  |  |
| ⬜ | 862 | [Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard 예비 |  |  |  |
| ⬜ | 1696 | [Jump Game VI](https://leetcode.com/problems/jump-game-vi/) | Medium 예비 |  |  |  |

## 13. Two Heaps

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | G |  |  |
| ⬜ | 480 | [Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) | Hard 예비 |  |  |  |

## 14. Trie + Backtracking

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | G |  |  |
| ⬜ | 472 | [Concatenated Words](https://leetcode.com/problems/concatenated-words/) | Hard 예비 |  |  |  |
