# 11. Backtracking

> 먼저 끝낼 트랙: 07 Binary Tree

## 개념 요약

### 무엇이고 언제 쓰나

백트래킹은 **선택 → 재귀로 다음 단계 → 선택 취소**를 반복하며 가능한 모든 경우를 만들어 보는 기법이다. 순열·조합·부분집합처럼 "모든 경우"를 구하는 문제, 또는 조건을 어기는 순간 가지를 잘라 내는(pruning) 퍼즐 문제에 쓴다. 경우의 수가 지수적이라 입력 크기가 작다(보통 n ≤ 20).

### 패턴을 알아보는 신호

- "모든 순열/조합/부분집합", "가능한 모든 경우를 반환" → 백트래킹
- 입력 크기가 아주 작다(n ≤ 15~20) → 완전 탐색을 의심
- 격자에서 단어 찾기, N-Queens, 스도쿠 → 백트래킹 + 조건 검사로 가지치기
- 중복 원소가 있는 조합 → 정렬 후 "같은 층에서 같은 값은 한 번만"

### 템플릿

```python
def subsets(nums: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    path: list[int] = []

    def backtrack(start: int) -> None:
        result.append(path[:])            # 지금 경로를 답으로 기록 (복사!)
        for i in range(start, len(nums)):
            path.append(nums[i])          # 1) 선택
            backtrack(i + 1)              # 2) 다음 단계
            path.pop()                    # 3) 선택 취소

    backtrack(0)
    return result
```

Easy에서는 재귀 자체에 익숙해지는 문제(피보나치 등)로 몸을 푼다. 이 트랙은 Easy 문제가 적어서 Easy가 3문제뿐이다.

### 비유

**미로 찾기**다. 갈림길에서 한쪽으로 가 보고(선택), 막히면 갈림길로 되돌아와(취소) 다른 쪽으로 간다. 되돌아올 때 내가 바닥에 놓은 표시(path)를 반드시 치워야 다음 길이 꼬이지 않는다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 46 | [Permutations](https://leetcode.com/problems/permutations/) | 대표 | G | 재 |  |
| ⬜ | 509 | [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | Easy |  | 재 |  |
| ⬜ | 1863 | [Sum of All Subset XOR Totals](https://leetcode.com/problems/sum-of-all-subset-xor-totals/) | Easy |  |  |  |
| ⬜ | 401 | [Binary Watch](https://leetcode.com/problems/binary-watch/) | Easy |  |  |  |
| ⬜ | 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | G |  |  |
| ⬜ | 77 | [Combinations](https://leetcode.com/problems/combinations/) | Medium |  | 재 |  |
| ⬜ | 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | G | 재 |  |
| ⬜ | 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | G | 재 |  |
| ⬜ | 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | G |  |  |
| ⬜ | 79 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | G |  |  |
| ⬜ | 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium 예비 |  |  |  |
| ⬜ | 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium 예비 |  |  |  |
| ⬜ | 47 | [Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium 예비 |  |  |  |
| ⬜ | 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium 예비 |  |  |  |
| ⬜ | 51 | [N-Queens](https://leetcode.com/problems/n-queens/) | Hard | G |  |  |
| ⬜ | 37 | [Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Hard | G |  |  |
| ⬜ | 52 | [N-Queens II](https://leetcode.com/problems/n-queens-ii/) | Hard 예비 |  |  |  |
| ⬜ | 140 | [Word Break II](https://leetcode.com/problems/word-break-ii/) | Hard 예비 |  |  |  |
| ⬜ | 282 | [Expression Add Operators](https://leetcode.com/problems/expression-add-operators/) | Hard 예비 |  |  |  |
