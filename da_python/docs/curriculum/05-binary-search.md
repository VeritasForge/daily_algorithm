# 05. Binary Search

> 먼저 끝낼 트랙: 02 Two Pointers

## 개념 요약

### 무엇이고 언제 쓰나

정렬돼 있거나 **"어느 지점부터 참이 되는"(단조) 성질**이 있으면, 범위를 매번 절반으로 줄여 O(log n)에 답을 찾는다. 배열에서 값을 찾는 것뿐 아니라 **답의 범위 자체를 이분 탐색**하는 경우("최소 속도 k는?")가 Medium 이상의 핵심이다.

### 패턴을 알아보는 신호

- 입력이 정렬돼 있다 + O(log n)을 요구
- "처음으로 ~가 되는 위치", "삽입 위치" → lower_bound
- 회전된 정렬 배열 → 매번 어느 쪽 절반이 정렬돼 있는지 확인
- "~를 만족하는 최소/최대 값" + 값이 커질수록 만족 여부가 한 번만 바뀜 → 답을 이분 탐색(조건 함수 + lower_bound)

### 템플릿: lower_bound

```python
def lower_bound(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums)          # hi는 '마지막 다음' 위치. 답이 len(nums)일 수도 있으므로
    while lo < hi:                 # 구간 [lo, hi)가 빌 때까지
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1           # mid는 답이 아님 → 오른쪽으로
        else:
            hi = mid               # mid가 답일 수도 있으므로 남겨 둠
    return lo                      # target 이상인 첫 위치
```

`hi = len(nums)`와 `lo < hi`, `hi = mid`는 한 세트다. 하나라도 바꾸면 무한 반복이나 한 칸 어긋남이 생긴다. 왜 그런지 설명할 수 있을 때까지 이 대표 문제를 다시 푼다.

### 비유

사전에서 단어를 찾을 때 첫 장부터 넘기지 않고 가운데를 펼쳐 "앞이냐 뒤냐"를 정하는 것과 같다. `git bisect`가 문제가 생긴 커밋을 찾는 방식도 똑같다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | 대표 |  | 재 |  |
| ⬜ | 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | G | 재 |  |
| ⬜ | 278 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | Easy | G | 재 |  |
| ⬜ | 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx/) | Easy |  | 재 |  |
| ⬜ | 374 | [Guess Number Higher or Lower](https://leetcode.com/problems/guess-number-higher-or-lower/) | Easy |  |  |  |
| ⬜ | 367 | [Valid Perfect Square](https://leetcode.com/problems/valid-perfect-square/) | Easy |  |  |  |
| ⬜ | 441 | [Arranging Coins](https://leetcode.com/problems/arranging-coins/) | Easy 예비 |  |  |  |
| ⬜ | 1351 | [Count Negative Numbers in a Sorted Matrix](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/) | Easy 예비 |  |  |  |
| ⬜ | 744 | [Find Smallest Letter Greater Than Target](https://leetcode.com/problems/find-smallest-letter-greater-than-target/) | Easy 예비 |  |  |  |
| ⬜ | 34 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium |  |  |  |
| ⬜ | 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | G | 재 |  |
| ⬜ | 153 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | G |  |  |
| ⬜ | 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | G |  |  |
| ⬜ | 875 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium |  |  |  |
| ⬜ | 1011 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium |  |  |  |
| ⬜ | 528 | [Random Pick with Weight](https://leetcode.com/problems/random-pick-with-weight/) | Medium | G |  |  |
| ⬜ | 81 | [Search in Rotated Sorted Array II](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/) | Medium 예비 |  |  |  |
| ⬜ | 162 | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Medium 예비 |  |  |  |
| ⬜ | 540 | [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | Medium 예비 |  |  |  |
| ⬜ | 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | G |  |  |
| ⬜ | 410 | [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Hard |  |  |  |
| ⬜ | 1095 | [Find in Mountain Array](https://leetcode.com/problems/find-in-mountain-array/) | Hard |  |  |  |
| ⬜ | 668 | [Kth Smallest Number in Multiplication Table](https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/) | Hard 예비 |  |  |  |
| ⬜ | 719 | [Find K-th Smallest Pair Distance](https://leetcode.com/problems/find-k-th-smallest-pair-distance/) | Hard 예비 |  |  |  |
| ⬜ | 2141 | [Maximum Running Time of N Computers](https://leetcode.com/problems/maximum-running-time-of-n-computers/) | Hard 예비 |  |  |  |
