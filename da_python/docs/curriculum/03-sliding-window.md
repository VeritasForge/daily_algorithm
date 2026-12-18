# 03. Sliding Window

> 먼저 끝낼 트랙: 02 Two Pointers

## 개념 요약

### 무엇이고 언제 쓰나

연속된 구간(부분 배열·부분 문자열)을 **오른쪽 끝을 한 칸씩 늘리면서**, 조건이 깨지면 **왼쪽 끝을 줄여** 다시 맞추는 기법이다. 각 원소가 창에 한 번 들어오고 한 번 나가므로 O(n)이다. 같은 방향으로 움직이는 Two Pointers의 특별한 경우다.

### 패턴을 알아보는 신호

- "연속된", "부분 문자열", "부분 배열" + "가장 긴 / 가장 짧은 / 개수"
- 길이 k인 구간이 고정 → 고정 크기 창(들어오는 값 더하고 나가는 값 빼기)
- "최대 k번 바꿀 수 있을 때 가장 긴" → 가변 창 + 창 안의 개수 세기
- 애너그램·순열이 포함되나 → 고정 크기 창 + 글자 개수 비교

### 템플릿: 가변 크기 창

```python
def longest_without_repeat(s: str) -> int:
    count: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        count[ch] = count.get(ch, 0) + 1          # 1) 오른쪽을 늘린다
        while count[ch] > 1:                       # 2) 조건이 깨지면
            count[s[left]] -= 1                    #    왼쪽을 줄인다
            left += 1
        best = max(best, right - left + 1)         # 3) 조건을 만족하는 창으로 답 갱신
    return best
```

"가장 짧은 창"을 구할 때는 2)와 3)의 순서가 바뀐다. 조건을 **만족하는 동안** 답을 갱신하면서 왼쪽을 줄인다.

### 비유

기차 창문으로 풍경을 보는 것과 같다. 창(구간)을 통째로 다시 보지 않고, 새로 들어온 풍경과 빠져나간 풍경만 반영한다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | 대표 | G | 재 |  |
| ⬜ | 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | G | 재 |  |
| ⬜ | 219 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | Easy |  | 재 |  |
| ⬜ | 643 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Easy |  |  |  |
| ⬜ | 1984 | [Minimum Difference Between Highest and Lowest of K Scores](https://leetcode.com/problems/minimum-difference-between-highest-and-lowest-of-k-scores/) | Easy |  |  |  |
| ⬜ | 1876 | [Substrings of Size Three with Distinct Characters](https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/) | Easy |  |  |  |
| ⬜ | 2379 | [Minimum Recolors to Get K Consecutive Black Blocks](https://leetcode.com/problems/minimum-recolors-to-get-k-consecutive-black-blocks/) | Easy 예비 |  |  |  |
| ⬜ | 1652 | [Defuse the Bomb](https://leetcode.com/problems/defuse-the-bomb/) | Easy 예비 |  |  |  |
| ⬜ | 2269 | [Find the K-Beauty of a Number](https://leetcode.com/problems/find-the-k-beauty-of-a-number/) | Easy 예비 |  |  |  |
| ⬜ | 424 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | G |  |  |
| ⬜ | 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium |  |  |  |
| ⬜ | 438 | [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | G |  |  |
| ⬜ | 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium |  |  |  |
| ⬜ | 1004 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Medium |  |  |  |
| ⬜ | 658 | [Find K Closest Elements](https://leetcode.com/problems/find-k-closest-elements/) | Medium | G |  |  |
| ⬜ | 904 | [Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Medium 예비 |  |  |  |
| ⬜ | 1456 | [Maximum Number of Vowels in a Substring of Given Length](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) | Medium 예비 |  |  |  |
| ⬜ | 713 | [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | Medium 예비 |  |  |  |
| ⬜ | 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | G |  |  |
| ⬜ | 30 | [Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/) | Hard |  |  |  |
| ⬜ | 995 | [Minimum Number of K Consecutive Bit Flips](https://leetcode.com/problems/minimum-number-of-k-consecutive-bit-flips/) | Hard 예비 |  |  |  |
| ⬜ | 992 | [Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/) | Hard 예비 |  |  |  |
| ⬜ | 2444 | [Count Subarrays With Fixed Bounds](https://leetcode.com/problems/count-subarrays-with-fixed-bounds/) | Hard 예비 |  |  |  |
