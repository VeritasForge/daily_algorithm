# 04. Stack & Queue

> 먼저 끝낼 트랙: 01 Array & Hash

## 개념 요약

### 무엇이고 언제 쓰나

- **스택(Stack)**: 마지막에 넣은 것을 먼저 꺼낸다(LIFO). Python에서는 `list`의 `append`/`pop`. 짝 맞추기, 되돌리기, 중첩 구조, 재귀를 반복문으로 바꿀 때 쓴다.
- **큐(Queue)**: 먼저 넣은 것을 먼저 꺼낸다(FIFO). Python에서는 `collections.deque`의 `append`/`popleft`. 순서대로 처리하기, BFS에 쓴다. `list.pop(0)`은 O(n)이라 쓰지 않는다.
- **단조 스택(Monotonic Stack)**: 스택 안을 항상 증가(또는 감소) 순서로 유지한다. "다음으로 큰 값"을 O(n)에 찾는다.

### 패턴을 알아보는 신호

- 괄호 짝, 태그 짝, "가장 최근 것과 비교" → 스택
- 후위 표기 계산, 중첩된 `3[a2[c]]` 풀기 → 스택
- "다음으로 큰/작은 값", "며칠 뒤에 더 따뜻해지나", 히스토그램 넓이 → 단조 스택
- 들어온 순서대로 처리, 최근 N초 동안의 요청 → 큐

### 템플릿: 단조 스택

```python
def next_greater(nums: list[int]) -> list[int]:
    ans = [-1] * len(nums)
    stack: list[int] = []                 # 아직 '다음 큰 값'을 못 찾은 인덱스들 (값이 감소하는 순서)
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x          # x가 그들의 '다음 큰 값'
        stack.append(i)
    return ans
```

### 비유

스택은 **팬케이크 더미**(위에서만 쌓고 뺀다), 큐는 **줄서기**(앞에서 빼고 뒤에 선다), 원형 큐는 **회전목마**(끝에 닿으면 다시 처음 칸으로)다. 직접 구현 문제 두 개(Min Stack, Design Circular Queue)를 푼 뒤 `collections.deque` 문서를 읽고 내 구현과 비교해 보면 좋다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | 직접 구현 | G |  |  |
| ⬜ | 622 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | 직접 구현 |  |  | 배열과 인덱스만으로 원형 구조 구현 |
| ⬜ | 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | G | 재 |  |
| ⬜ | 232 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Easy | G | 재 |  |
| ⬜ | 225 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Easy |  | 재 |  |
| ⬜ | 682 | [Baseball Game](https://leetcode.com/problems/baseball-game/) | Easy |  |  |  |
| ⬜ | 933 | [Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | Easy | G |  | 대체: Design Hit Counter |
| ⬜ | 1047 | [Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | Easy |  |  |  |
| ⬜ | 1544 | [Make The String Great](https://leetcode.com/problems/make-the-string-great/) | Easy 예비 |  |  |  |
| ⬜ | 1475 | [Final Prices With a Special Discount in a Shop](https://leetcode.com/problems/final-prices-with-a-special-discount-in-a-shop/) | Easy 예비 |  |  |  |
| ⬜ | 1598 | [Crawler Log Folder](https://leetcode.com/problems/crawler-log-folder/) | Easy 예비 |  |  |  |
| ⬜ | 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | G |  |  |
| ⬜ | 394 | [Decode String](https://leetcode.com/problems/decode-string/) | Medium | G | 재 |  |
| ⬜ | 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | G |  |  |
| ⬜ | 901 | [Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Medium |  |  |  |
| ⬜ | 735 | [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Medium | G |  |  |
| ⬜ | 227 | [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii/) | Medium | G |  |  |
| ⬜ | 71 | [Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium 예비 |  |  |  |
| ⬜ | 853 | [Car Fleet](https://leetcode.com/problems/car-fleet/) | Medium 예비 |  |  |  |
| ⬜ | 402 | [Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Medium 예비 |  |  |  |
| ⬜ | 641 | [Design Circular Deque](https://leetcode.com/problems/design-circular-deque/) | Medium 예비 |  |  |  |
| ⬜ | 1670 | [Design Front Middle Back Queue](https://leetcode.com/problems/design-front-middle-back-queue/) | Medium 예비 |  |  |  |
| ⬜ | 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | G |  |  |
| ⬜ | 32 | [Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard | G |  |  |
| ⬜ | 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Hard | G |  |  |
| ⬜ | 85 | [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | Hard 예비 |  |  |  |
| ⬜ | 1944 | [Number of Visible People in a Queue](https://leetcode.com/problems/number-of-visible-people-in-a-queue/) | Hard 예비 |  |  |  |
| ⬜ | 1793 | [Maximum Score of a Good Subarray](https://leetcode.com/problems/maximum-score-of-a-good-subarray/) | Hard 예비 |  |  |  |
