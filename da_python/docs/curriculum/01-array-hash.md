# 01. Array & Hash

> 먼저 끝낼 트랙: 없음 (여기서 시작)

## 개념 요약

### 무엇이고 언제 쓰나

- **배열(Array)**: 번호(인덱스)로 바로 꺼내는 칸들의 줄. 인덱스 접근은 O(1), 중간 삽입·삭제는 O(n).
- **해시 맵(Hash Map, Python `dict`)**: 키로 값을 바로 찾는 표. 찾기·넣기·지우기가 평균 O(1). "본 적 있나?", "몇 번 나왔나?"를 O(1)로 답해 준다.
- 이중 반복문(O(n²))을 해시 맵 한 번 순회(O(n))로 줄이는 것이 이 트랙의 핵심이다.

### 패턴을 알아보는 신호

- "두 수의 합이 target", "짝을 찾아라" → 지나온 값을 해시 맵에 저장해 두고 짝을 조회
- "중복이 있나", "몇 번 나오나", "애너그램" → 개수 세기(`collections.Counter` 또는 dict)
- "합이 k인 연속 부분 배열의 개수" → 누적합(prefix sum) + 해시 맵
- 같은 그룹끼리 묶기(애너그램 묶기) → 정규화한 값(정렬한 문자열 등)을 키로

### 템플릿: 누적합 + 해시 맵

```python
def count_subarrays_with_sum(nums: list[int], k: int) -> int:
    seen = {0: 1}          # 누적합 0이 한 번 나온 상태에서 시작
    total = count = 0
    for x in nums:
        total += x
        count += seen.get(total - k, 0)   # 앞에서 total-k가 나온 만큼 구간이 생김
        seen[total] = seen.get(total, 0) + 1
    return count
```

### 비유

해시 맵은 **사물함**이다. 이름표(키)만 알면 몇 번째 칸인지 세지 않고 바로 연다. 직접 구현 문제(Design HashMap)에서는 이름표를 칸 번호로 바꾸는 규칙(해시 함수)과, 두 이름이 같은 칸에 몰릴 때(충돌) 그 칸에 목록으로 이어 붙이는 방법(chaining)을 직접 만든다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 706 | [Design HashMap](https://leetcode.com/problems/design-hashmap/) | 직접 구현 |  |  | 충돌 처리(chaining)까지 직접 구현 |
| ⬜ | 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | G | 재 |  |
| ⬜ | 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | G | 재 |  |
| ⬜ | 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | G | 재 |  |
| ⬜ | 383 | [Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | G | 재 |  |
| ⬜ | 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | G | 재 |  |
| ⬜ | 409 | [Longest Palindrome](https://leetcode.com/problems/longest-palindrome/) | Easy | G | 재 |  |
| ⬜ | 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | G | 재 |  |
| ⬜ | 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Easy 예비 |  | 재 |  |
| ⬜ | 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) | Easy 예비 |  | 재 |  |
| ⬜ | 1309 | [Decrypt String from Alphabet to Integer Mapping](https://leetcode.com/problems/decrypt-string-from-alphabet-to-integer-mapping/) | Easy 예비 |  | 재 |  |
| ⬜ | 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | G |  |  |
| ⬜ | 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | G |  |  |
| ⬜ | 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | G |  |  |
| ⬜ | 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | G |  |  |
| ⬜ | 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | G |  |  |
| ⬜ | 525 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Medium | G |  |  |
| ⬜ | 8 | [String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/) | Medium | G | 재 |  |
| ⬜ | 179 | [Largest Number](https://leetcode.com/problems/largest-number/) | Medium | G |  |  |
| ⬜ | 443 | [String Compression](https://leetcode.com/problems/string-compression/) | Medium | G |  | 대체: Encode and Decode Strings |
| ⬜ | 229 | [Majority Element II](https://leetcode.com/problems/majority-element-ii/) | Medium 예비 |  | 재 |  |
| ⬜ | 304 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium 예비 |  |  |  |
| ⬜ | 974 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium 예비 |  |  |  |
| ⬜ | 41 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | Hard | G |  |  |
| ⬜ | 336 | [Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/) | Hard | G |  |  |
| ⬜ | 149 | [Max Points on a Line](https://leetcode.com/problems/max-points-on-a-line/) | Hard 예비 |  |  |  |
| ⬜ | 381 | [Insert Delete GetRandom O(1) - Duplicates allowed](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed/) | Hard 예비 |  |  |  |
| ⬜ | 1074 | [Number of Submatrices That Sum to Target](https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/) | Hard 예비 |  |  |  |
