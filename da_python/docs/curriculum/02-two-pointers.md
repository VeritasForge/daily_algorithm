# 02. Two Pointers

> 먼저 끝낼 트랙: 01 Array & Hash

## 개념 요약

### 무엇이고 언제 쓰나

배열이나 문자열 위에 **인덱스 두 개**를 두고, 조건에 따라 한쪽씩 움직이며 O(n²) 탐색을 O(n)으로 줄인다. 두 가지 모양이 있다.

- **양 끝에서 좁혀 오기**: 정렬된 배열의 두 수의 합, 회문 검사, 물 담기
- **같은 방향으로 따라가기**: 읽는 포인터와 쓰는 포인터로 배열을 제자리에서 고치기(중복 제거, 0 옮기기)

### 패턴을 알아보는 신호

- 입력이 **정렬돼 있다** + 두 값의 관계를 찾는다 → 양 끝 포인터
- "제자리에서(in-place)", "추가 메모리 O(1)" → 읽기·쓰기 포인터
- 회문(앞뒤가 같음) → 양 끝에서 비교
- 세 수의 합 → 하나를 고정하고 나머지 둘에 양 끝 포인터

### 템플릿

```python
def two_sum_sorted(nums: list[int], target: int) -> tuple[int, int] | None:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return lo, hi
        if s < target:
            lo += 1        # 합을 키워야 하므로 작은 쪽을 버림
        else:
            hi -= 1        # 합을 줄여야 하므로 큰 쪽을 버림
    return None


def remove_duplicates_sorted(nums: list[int]) -> int:
    write = 0
    for read in range(len(nums)):
        if read == 0 or nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write += 1
    return write           # 앞의 write개가 중복 없는 결과
```

### 비유

책장 양 끝에서 두 사람이 가운데로 걸어오며 책을 비교하는 모습이다. 한 사람이 걸음을 옮길 때마다 "이쪽에는 더 볼 것이 없다"는 사실이 확정되므로 되돌아갈 필요가 없다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | 대표 | G | 재 |  |
| ⬜ | 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy |  | 재 |  |
| ⬜ | 27 | [Remove Element](https://leetcode.com/problems/remove-element/) | Easy |  | 재 |  |
| ⬜ | 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Easy |  | 재 |  |
| ⬜ | 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | G | 재 |  |
| ⬜ | 977 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Easy | G |  |  |
| ⬜ | 844 | [Backspace String Compare](https://leetcode.com/problems/backspace-string-compare/) | Easy | G |  |  |
| ⬜ | 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) | Easy |  | 재 |  |
| ⬜ | 228 | [Summary Ranges](https://leetcode.com/problems/summary-ranges/) | Easy |  | 재 |  |
| ⬜ | 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Easy 예비 |  |  |  |
| ⬜ | 680 | [Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii/) | Easy 예비 |  |  |  |
| ⬜ | 1768 | [Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/) | Easy 예비 |  |  |  |
| ⬜ | 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium |  |  |  |
| ⬜ | 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | G | 재 |  |
| ⬜ | 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Medium | G |  |  |
| ⬜ | 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | G | 재 |  |
| ⬜ | 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | G | 재 |  |
| ⬜ | 189 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | Medium | G |  |  |
| ⬜ | 31 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium | G |  |  |
| ⬜ | 18 | [4Sum](https://leetcode.com/problems/4sum/) | Medium 예비 |  |  |  |
| ⬜ | 881 | [Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Medium 예비 |  |  |  |
| ⬜ | 1679 | [Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/) | Medium 예비 |  |  |  |
| ⬜ | 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | G |  |  |
| ⬜ | 1537 | [Get the Maximum Score](https://leetcode.com/problems/get-the-maximum-score/) | Hard |  |  |  |
| ⬜ | 2009 | [Minimum Number of Operations to Make Array Continuous](https://leetcode.com/problems/minimum-number-of-operations-to-make-array-continuous/) | Hard 예비 |  |  |  |
| ⬜ | 1163 | [Last Substring in Lexicographical Order](https://leetcode.com/problems/last-substring-in-lexicographical-order/) | Hard 예비 |  |  |  |
| ⬜ | 214 | [Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) | Hard 예비 |  |  |  |
