# 17. Bit Manipulation

> 먼저 끝낼 트랙: 15 1-D Dynamic Programming

## 개념 요약

### 무엇이고 언제 쓰나

정수를 **2진수 비트**로 보고 AND(`&`), OR(`|`), XOR(`^`), 시프트(`<<`, `>>`)로 다룬다. 메모리를 거의 쓰지 않고 O(1)에 끝나는 요령이 많다. Python 정수는 크기 제한이 없어서, 32비트 문제에서는 `& 0xFFFFFFFF`로 잘라 줘야 할 때가 있다.

### 패턴을 알아보는 신호

- "한 번만 나오는 수"(나머지는 두 번) → 전부 XOR (`a ^ a = 0`, `a ^ 0 = a`)
- "1인 비트의 개수" → `x & (x - 1)`은 가장 낮은 1비트를 지운다
- "2의 거듭제곱인가" → `x > 0 and x & (x - 1) == 0`
- 빠진 수 찾기 → 0..n과 배열 원소를 전부 XOR
- 덧셈을 `+` 없이 → 자리올림 = `(a & b) << 1`, 자리올림 없는 합 = `a ^ b`

### 템플릿

```python
def count_ones(x: int) -> int:
    count = 0
    while x:
        x &= x - 1          # 가장 낮은 1비트를 하나 지움
        count += 1
    return count


def single_number(nums: list[int]) -> int:
    result = 0
    for x in nums:
        result ^= x         # 짝으로 나온 수는 서로 지워짐
    return result
```

이 트랙은 Hard 없이 Easy·Medium만 있는 작은 트랙이다.

### 비유

**전등 스위치 줄**이다. XOR은 "스위치를 한 번 더 누르면 원래대로"라서, 두 번 누른 스위치는 모두 꺼지고 한 번만 누른 스위치만 켜져 남는다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 136 | [Single Number](https://leetcode.com/problems/single-number/) | 대표 | G | 재 |  |
| ⬜ | 191 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | G | 재 |  |
| ⬜ | 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | G | 재 |  |
| ⬜ | 190 | [Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Easy | G | 재 |  |
| ⬜ | 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | G | 재 |  |
| ⬜ | 231 | [Power of Two](https://leetcode.com/problems/power-of-two/) | Easy |  | 재 |  |
| ⬜ | 461 | [Hamming Distance](https://leetcode.com/problems/hamming-distance/) | Easy 예비 |  |  |  |
| ⬜ | 342 | [Power of Four](https://leetcode.com/problems/power-of-four/) | Easy 예비 |  | 재 |  |
| ⬜ | 1486 | [XOR Operation in an Array](https://leetcode.com/problems/xor-operation-in-an-array/) | Easy 예비 |  |  |  |
| ⬜ | 67 | [Add Binary](https://leetcode.com/problems/add-binary/) | Medium | G | 재 |  |
| ⬜ | 7 | [Reverse Integer](https://leetcode.com/problems/reverse-integer/) | Medium | G |  |  |
| ⬜ | 371 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Medium |  |  |  |
| ⬜ | 201 | [Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | Medium |  |  |  |
| ⬜ | 137 | [Single Number II](https://leetcode.com/problems/single-number-ii/) | Medium |  |  |  |
| ⬜ | 3133 | [Minimum Array End](https://leetcode.com/problems/minimum-array-end/) | Medium 예비 |  |  |  |
| ⬜ | 260 | [Single Number III](https://leetcode.com/problems/single-number-iii/) | Medium 예비 |  |  |  |
| ⬜ | 477 | [Total Hamming Distance](https://leetcode.com/problems/total-hamming-distance/) | Medium 예비 |  |  |  |
