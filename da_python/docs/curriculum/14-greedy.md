# 14. Greedy

> 먼저 끝낼 트랙: 09 Heap / Priority Queue

## 개념 요약

### 무엇이고 언제 쓰나

그리디(Greedy)는 **매 순간 지금 가장 좋아 보이는 선택**을 하고 뒤돌아보지 않는다. 빠르고 코드가 짧지만, 그 선택이 전체 최적을 보장한다는 근거가 있어야 한다. 근거를 못 찾으면 DP를 의심한다.

### 패턴을 알아보는 신호

- 정렬하고 나면 "작은 것부터/큰 것부터 하나씩 고르면 된다"가 보인다(쿠키 나눠 주기, 트럭 싣기)
- "끝까지 도달할 수 있나", "최소 점프" → 지금까지 닿을 수 있는 가장 먼 곳만 기억
- 최대 부분 배열 합 → 지금까지의 합이 음수면 버리고 새로 시작(Kadane)
- 반례 하나로 깨지는지 작은 입력으로 먼저 시험해 본다

### 템플릿

```python
def can_jump(nums: list[int]) -> bool:
    reach = 0                          # 지금까지 닿을 수 있는 가장 먼 인덱스
    for i, step in enumerate(nums):
        if i > reach:
            return False               # 여기까지 오지도 못함
        reach = max(reach, i + step)
    return True


def max_subarray(nums: list[int]) -> int:
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)          # 앞의 합이 손해면 버리고 x부터 새로 시작
        best = max(best, cur)
    return best
```

### 비유

**거스름돈 주기**다. 큰 동전부터 줄 수 있는 만큼 주면 동전 수가 최소가 된다. 단, 동전 단위가 특이하면(1, 3, 4원) 이 방법이 틀린다. 그리디는 "이 규칙이 왜 항상 맞는가"를 스스로 설명할 수 있을 때만 쓴다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | 대표 | G | 재 |  |
| ⬜ | 860 | [Lemonade Change](https://leetcode.com/problems/lemonade-change/) | Easy |  |  |  |
| ⬜ | 455 | [Assign Cookies](https://leetcode.com/problems/assign-cookies/) | Easy |  |  |  |
| ⬜ | 1710 | [Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/) | Easy |  |  |  |
| ⬜ | 605 | [Can Place Flowers](https://leetcode.com/problems/can-place-flowers/) | Easy |  |  |  |
| ⬜ | 976 | [Largest Perimeter Triangle](https://leetcode.com/problems/largest-perimeter-triangle/) | Easy |  |  |  |
| ⬜ | 2160 | [Minimum Sum of Four Digit Number After Splitting Digits](https://leetcode.com/problems/minimum-sum-of-four-digit-number-after-splitting-digits/) | Easy 예비 |  |  |  |
| ⬜ | 561 | [Array Partition](https://leetcode.com/problems/array-partition/) | Easy 예비 |  |  |  |
| ⬜ | 1323 | [Maximum 69 Number](https://leetcode.com/problems/maximum-69-number/) | Easy 예비 |  |  |  |
| ⬜ | 122 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Medium |  |  |  |
| ⬜ | 55 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium | G |  |  |
| ⬜ | 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium |  |  |  |
| ⬜ | 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | G |  |  |
| ⬜ | 763 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium |  |  |  |
| ⬜ | 846 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | Medium |  |  |  |
| ⬜ | 678 | [Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/) | Medium 예비 |  |  |  |
| ⬜ | 1899 | [Merge Triplets to Form Target Triplet](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/) | Medium 예비 |  |  |  |
| ⬜ | 918 | [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | Medium 예비 |  |  |  |
| ⬜ | 135 | [Candy](https://leetcode.com/problems/candy/) | Hard |  |  |  |
| ⬜ | 871 | [Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) | Hard |  |  |  |
| ⬜ | 330 | [Patching Array](https://leetcode.com/problems/patching-array/) | Hard 예비 |  |  |  |
| ⬜ | 1326 | [Minimum Number of Taps to Open to Water a Garden](https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/) | Hard 예비 |  |  |  |
| ⬜ | 321 | [Create Maximum Number](https://leetcode.com/problems/create-maximum-number/) | Hard 예비 |  |  |  |
