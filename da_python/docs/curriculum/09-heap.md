# 09. Heap / Priority Queue

> 먼저 끝낼 트랙: 07 Binary Tree

## 개념 요약

### 무엇이고 언제 쓰나

힙(Heap)은 **가장 작은(또는 큰) 값을 O(1)에 보고, O(log n)에 넣고 꺼내는** 자료구조다. 배열 하나에 완전 이진 트리를 담는다(인덱스 `i`의 자식은 `2i+1`, `2i+2`). Python `heapq`는 최소 힙이며, 최대 힙이 필요하면 값에 `-`를 붙여 넣는다.

### 패턴을 알아보는 신호

- "가장 큰 k개", "k번째로 큰" → 크기 k짜리 **최소** 힙(넘치면 가장 작은 것을 버림)
- "가장 작은/가까운 k개" → 크기 k짜리 **최대** 힙(값에 `-`를 붙여 넣고, 넘치면 가장 큰 것을 버림)
- 여러 개의 정렬된 목록을 하나로 → 각 목록의 맨 앞을 힙에
- "매번 가장 급한/싼 것부터 처리"(작업 스케줄, 최단 경로) → 힙에서 꺼내며 진행
- 스트림의 중앙값 → 힙 두 개(2단계 조합 문제)

### 템플릿

```python
import heapq


def k_largest(nums: list[int], k: int) -> list[int]:
    heap: list[int] = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)        # 가장 작은 것을 버려서 큰 k개만 남김
    return sorted(heap, reverse=True)


def sift_down(a: list[int], i: int, n: int) -> None:
    """최대 힙에서 a[i]를 제자리로 내린다 (heap sort 직접 구현의 핵심)."""
    while True:
        big, l, r = i, 2 * i + 1, 2 * i + 2
        if l < n and a[l] > a[big]:
            big = l
        if r < n and a[r] > a[big]:
            big = r
        if big == i:
            return
        a[i], a[big] = a[big], a[i]
        i = big
```

### 비유

**토너먼트**다. 우승자(최솟값)는 항상 꼭대기에 있고, 우승자가 빠지면 그 아래 경기만 다시 치러서(log n번) 새 우승자를 올린다. 직접 구현(912)을 마친 뒤 `heapq` 소스의 `_siftdown`/`_siftup`을 읽어 내 구현과 비교해 보면 좋다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | 직접 구현 |  |  | heapq 없이 heap sort로 풀기 (sift up/down 직접 구현) |
| ⬜ | 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy |  |  |  |
| ⬜ | 1046 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy |  |  |  |
| ⬜ | 506 | [Relative Ranks](https://leetcode.com/problems/relative-ranks/) | Easy |  |  |  |
| ⬜ | 1337 | [The K Weakest Rows in a Matrix](https://leetcode.com/problems/the-k-weakest-rows-in-a-matrix/) | Easy |  |  |  |
| ⬜ | 2558 | [Take Gifts From the Richest Pile](https://leetcode.com/problems/take-gifts-from-the-richest-pile/) | Easy |  |  |  |
| ⬜ | 1464 | [Maximum Product of Two Elements in an Array](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/) | Easy 예비 |  |  |  |
| ⬜ | 3264 | [Final Array State After K Multiplication Operations I](https://leetcode.com/problems/final-array-state-after-k-multiplication-operations-i/) | Easy 예비 |  |  |  |
| ⬜ | 2099 | [Find Subsequence of Length K With the Largest Sum](https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum/) | Easy 예비 |  |  |  |
| ⬜ | 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | G |  |  |
| ⬜ | 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | G |  |  |
| ⬜ | 692 | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Medium | G |  |  |
| ⬜ | 767 | [Reorganize String](https://leetcode.com/problems/reorganize-string/) | Medium |  |  |  |
| ⬜ | 1834 | [Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu/) | Medium |  |  |  |
| ⬜ | 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Medium 예비 |  |  |  |
| ⬜ | 1094 | [Car Pooling](https://leetcode.com/problems/car-pooling/) | Medium 예비 |  |  |  |
| ⬜ | 1405 | [Longest Happy String](https://leetcode.com/problems/longest-happy-string/) | Medium 예비 |  |  |  |
| ⬜ | 632 | [Smallest Range Covering Elements from K Lists](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/) | Hard | G |  |  |
| ⬜ | 502 | [IPO](https://leetcode.com/problems/ipo/) | Hard |  |  |  |
| ⬜ | 857 | [Minimum Cost to Hire K Workers](https://leetcode.com/problems/minimum-cost-to-hire-k-workers/) | Hard 예비 |  |  |  |
| ⬜ | 407 | [Trapping Rain Water II](https://leetcode.com/problems/trapping-rain-water-ii/) | Hard 예비 |  |  |  |
| ⬜ | 1383 | [Maximum Performance of a Team](https://leetcode.com/problems/maximum-performance-of-a-team/) | Hard 예비 |  |  |  |
