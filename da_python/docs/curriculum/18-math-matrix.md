# 18. Math & Matrix

> 먼저 끝낼 트랙: 16 2-D Dynamic Programming · 17 Bit Manipulation

## 개념 요약

### 무엇이고 언제 쓰나

- **수학**: 자릿수 다루기(`% 10`, `// 10`), 진법 변환(엑셀 열 이름), 최대공약수(GCD), 빠른 거듭제곱. 정답보다 **경계값**(0, 음수, 오버플로)에서 많이 틀린다.
- **행렬(Matrix)**: 2차원 배열을 돌리기·뒤집기·나선형으로 읽기. 인덱스 계산을 종이에 그려 보는 것이 가장 빠르다.

### 패턴을 알아보는 신호

- 자릿수, 회문 숫자, 숫자 뒤집기 → `% 10`과 `// 10` 반복
- 행렬 90도 회전 → 전치(transpose) 후 각 행 뒤집기
- 나선형 순회 → 위·오른쪽·아래·왼쪽 경계 네 개를 줄여 가며
- 행렬을 제자리에서 표시(0으로 만들기) → 첫 행·첫 열을 표시 칸으로 재사용
- `x^n` → n을 반으로 나누며 제곱(O(log n))

### 템플릿

```python
def rotate(matrix: list[list[int]]) -> None:
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]   # 1) 전치
    for row in matrix:
        row.reverse()                                                 # 2) 각 행 뒤집기


def spiral(matrix: list[list[int]]) -> list[int]:
    out: list[int] = []
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        out += [matrix[top][j] for j in range(left, right + 1)]; top += 1
        out += [matrix[i][right] for i in range(top, bottom + 1)]; right -= 1
        if top <= bottom:
            out += [matrix[bottom][j] for j in range(right, left - 1, -1)]; bottom -= 1
        if left <= right:
            out += [matrix[i][left] for i in range(bottom, top - 1, -1)]; left += 1
    return out
```

이 트랙은 Hard 없이 Easy·Medium만 있는 작은 트랙이다.

### 비유

나선형 순회는 **양파 껍질 벗기기**다. 바깥 껍질 한 바퀴를 읽고 나면 안쪽에 같은 모양의 작은 양파가 남는다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | 대표 | G | 재 |  |
| ⬜ | 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | Easy | G | 재 |  |
| ⬜ | 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) | Easy | G | 재 |  |
| ⬜ | 66 | [Plus One](https://leetcode.com/problems/plus-one/) | Easy |  | 재 |  |
| ⬜ | 168 | [Excel Sheet Column Title](https://leetcode.com/problems/excel-sheet-column-title/) | Easy |  | 재 |  |
| ⬜ | 171 | [Excel Sheet Column Number](https://leetcode.com/problems/excel-sheet-column-number/) | Easy |  | 재 |  |
| ⬜ | 202 | [Happy Number](https://leetcode.com/problems/happy-number/) | Easy |  | 재 |  |
| ⬜ | 326 | [Power of Three](https://leetcode.com/problems/power-of-three/) | Easy |  | 재 |  |
| ⬜ | 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) | Easy 예비 |  |  |  |
| ⬜ | 1071 | [Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/) | Easy 예비 |  |  |  |
| ⬜ | 1572 | [Matrix Diagonal Sum](https://leetcode.com/problems/matrix-diagonal-sum/) | Easy 예비 |  |  |  |
| ⬜ | 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | G |  |  |
| ⬜ | 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | G |  |  |
| ⬜ | 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | G |  |  |
| ⬜ | 43 | [Multiply Strings](https://leetcode.com/problems/multiply-strings/) | Medium |  |  |  |
| ⬜ | 289 | [Game of Life](https://leetcode.com/problems/game-of-life/) | Medium |  |  |  |
| ⬜ | 2013 | [Detect Squares](https://leetcode.com/problems/detect-squares/) | Medium 예비 |  |  |  |
| ⬜ | 12 | [Integer to Roman](https://leetcode.com/problems/integer-to-roman/) | Medium 예비 |  |  |  |
| ⬜ | 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) | Medium 예비 |  |  |  |
