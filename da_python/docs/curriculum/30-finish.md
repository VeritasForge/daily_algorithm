# 30. 마무리

> 먼저 끝낼 파일: 21 섞어 풀기

이 단계는 두 부분이다. 먼저 남은 Grind 문제를 정리하고, 그다음 한 번도 본 적 없는 문제 50개로 실력을 확인한다. 시간은 기록하지 않는다.

## 1. 남은 Grind 문제 정리

1. 아직 성공하지 못한 Grind 문제를 뽑는다. 연속 3문제 성공으로 레벨을 건너뛰며 남겨 둔 문제(⬜)와 실패한 문제(❌)가 나온다.

   ```bash
   grep -hE '^\| (⬜|❌) .*\| G \|' docs/curriculum/*.md
   ```

2. `retry.md`에 남은 문제와 함께 **트랙 구분 없이 섞어서** 빈 파일에서 푼다. 21 섞어 풀기처럼 "패턴 + 근거"를 먼저 적는다.
3. 성공하면 원래 트랙 파일의 상태를 ✅ 또는 🔁로 바꾼다.

## 2. 처음 보는 50문제

유명한 문제 목록 4개(LeetCode Top Interview 150, LeetCode 75, LeetCode Top 100 Liked, NeetCode 250)에서 1·2단계에 들어가지 않은 무료 문제 50개다(Easy 11 · Medium 35 · Hard 4). 이 목록들의 나머지 문제는 1·2단계 표에 이미 들어 있다. Blind 75와 NeetCode 150은 유료 문제를 빼면 전부 1·2단계에 있다.

1. 표의 위에서 아래 순서로 푼다. 순서는 무작위로 섞어 두었다.
2. 21 섞어 풀기처럼 코드를 쓰기 전에 **"패턴: ○○, 근거: △△"**를 먼저 적고, 다 푼 뒤 "패턴 보기"로 확인한다. "패턴 보기"는 원래 목록이 그 문제를 분류한 이름이다.
3. 힌트 판정과 `retry.md` 규칙은 다른 파일과 같다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 337 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Trees</details> |
| ⬜ | 6 | [Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Array / String</details> |
| ⬜ | 1489 | [Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree](https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/) | Hard |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Advanced Graphs</details> |
| ⬜ | 705 | [Design HashSet](https://leetcode.com/problems/design-hashset/) | Easy |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Arrays & Hashing</details> |
| ⬜ | 2709 | [Greatest Common Divisor Traversal](https://leetcode.com/problems/greatest-common-divisor-traversal/) | Hard |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Advanced Graphs</details> |
| ⬜ | 1318 | [Minimum Flips to Make a OR b Equal to c](https://leetcode.com/problems/minimum-flips-to-make-a-or-b-equal-to-c/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Bit Manipulation</details> |
| ⬜ | 2215 | [Find the Difference of Two Arrays](https://leetcode.com/problems/find-the-difference-of-two-arrays/) | Easy |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Hash Map / Set</details> |
| ⬜ | 274 | [H-Index](https://leetcode.com/problems/h-index/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Array / String</details> |
| ⬜ | 373 | [Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Heap</details> |
| ⬜ | 1049 | [Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>2-D Dynamic Programming</details> |
| ⬜ | 790 | [Domino and Tromino Tiling](https://leetcode.com/problems/domino-and-tromino-tiling/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>DP - 1D</details> |
| ⬜ | 649 | [Dota2 Senate](https://leetcode.com/problems/dota2-senate/) | Medium |  |  | 목록: LeetCode 75 · NeetCode 250 · <details><summary>패턴 보기</summary>Queue / Greedy</details> |
| ⬜ | 2352 | [Equal Row and Column Pairs](https://leetcode.com/problems/equal-row-and-column-pairs/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Hash Map / Set</details> |
| ⬜ | 117 | [Populating Next Right Pointers in Each Node II](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Binary Tree General</details> |
| ⬜ | 290 | [Word Pattern](https://leetcode.com/problems/word-pattern/) | Easy |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Hashmap</details> |
| ⬜ | 1871 | [Jump Game VII](https://leetcode.com/problems/jump-game-vii/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Greedy</details> |
| ⬜ | 714 | [Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>DP - Multidimensional</details> |
| ⬜ | 1929 | [Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/) | Easy |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Arrays & Hashing</details> |
| ⬜ | 2807 | [Insert Greatest Common Divisors in Linked List](https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Math & Geometry</details> |
| ⬜ | 1431 | [Kids With the Greatest Number of Candies](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/) | Easy |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Array / String</details> |
| ⬜ | 433 | [Minimum Genetic Mutation](https://leetcode.com/problems/minimum-genetic-mutation/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Graph BFS</details> |
| ⬜ | 334 | [Increasing Triplet Subsequence](https://leetcode.com/problems/increasing-triplet-subsequence/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Array / String</details> |
| ⬜ | 2300 | [Successful Pairs of Spells and Potions](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Binary Search</details> |
| ⬜ | 1325 | [Delete Leaves With a Given Value](https://leetcode.com/problems/delete-leaves-with-a-given-value/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Trees</details> |
| ⬜ | 1207 | [Unique Number of Occurrences](https://leetcode.com/problems/unique-number-of-occurrences/) | Easy |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Hash Map / Set</details> |
| ⬜ | 2542 | [Maximum Subsequence Score](https://leetcode.com/problems/maximum-subsequence-score/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Heap / Priority Queue</details> |
| ⬜ | 427 | [Construct Quad Tree](https://leetcode.com/problems/construct-quad-tree/) | Medium |  |  | 목록: Top Interview 150 · NeetCode 250 · <details><summary>패턴 보기</summary>Divide & Conquer / Trees</details> |
| ⬜ | 698 | [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Backtracking</details> |
| ⬜ | 909 | [Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Graph BFS</details> |
| ⬜ | 2390 | [Removing Stars From a String](https://leetcode.com/problems/removing-stars-from-a-string/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Stack</details> |
| ⬜ | 345 | [Reverse Vowels of a String](https://leetcode.com/problems/reverse-vowels-of-a-string/) | Easy |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Array / String</details> |
| ⬜ | 188 | [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) | Hard |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Multidimensional DP</details> |
| ⬜ | 473 | [Matchsticks to Square](https://leetcode.com/problems/matchsticks-to-square/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Backtracking</details> |
| ⬜ | 1657 | [Determine if Two Strings Are Close](https://leetcode.com/problems/determine-if-two-strings-are-close/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Hash Map / Set</details> |
| ⬜ | 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium |  |  | 목록: Top 100 Liked · <details><summary>패턴 보기</summary>Linked Lists</details> |
| ⬜ | 2462 | [Total Cost to Hire K Workers](https://leetcode.com/problems/total-cost-to-hire-k-workers/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Heap / Priority Queue</details> |
| ⬜ | 2336 | [Smallest Number in Infinite Set](https://leetcode.com/problems/smallest-number-in-infinite-set/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Heap / Priority Queue</details> |
| ⬜ | 724 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Easy |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Prefix Sum</details> |
| ⬜ | 1466 | [Reorder Routes to Make All Paths Lead to the City Zero](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Graphs - DFS</details> |
| ⬜ | 872 | [Leaf-Similar Trees](https://leetcode.com/problems/leaf-similar-trees/) | Easy |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Binary Tree - DFS</details> |
| ⬜ | 978 | [Longest Turbulent Subarray](https://leetcode.com/problems/longest-turbulent-subarray/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Greedy</details> |
| ⬜ | 1732 | [Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude/) | Easy |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Prefix Sum</details> |
| ⬜ | 1140 | [Stone Game II](https://leetcode.com/problems/stone-game-ii/) | Medium |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>2-D Dynamic Programming</details> |
| ⬜ | 68 | [Text Justification](https://leetcode.com/problems/text-justification/) | Hard |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Array / String</details> |
| ⬜ | 82 | [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Linked List</details> |
| ⬜ | 953 | [Verifying an Alien Dictionary](https://leetcode.com/problems/verifying-an-alien-dictionary/) | Easy |  |  | 목록: NeetCode 250 · <details><summary>패턴 보기</summary>Graphs</details> |
| ⬜ | 240 | [Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Medium |  |  | 목록: Top 100 Liked · <details><summary>패턴 보기</summary>Matrix</details> |
| ⬜ | 172 | [Factorial Trailing Zeroes](https://leetcode.com/problems/factorial-trailing-zeroes/) | Medium |  |  | 목록: Top Interview 150 · <details><summary>패턴 보기</summary>Math</details> |
| ⬜ | 1161 | [Maximum Level Sum of a Binary Tree](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Binary Tree - BFS</details> |
| ⬜ | 1372 | [Longest ZigZag Path in a Binary Tree](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/) | Medium |  |  | 목록: LeetCode 75 · <details><summary>패턴 보기</summary>Binary Tree - DFS</details> |

## 완료

아래 두 명령의 결과가 각각 **169**와 **50**이 되면 커리큘럼 완료다.

```bash
grep -hE '^\| (✅|🔁) .*\| G \|' docs/curriculum/*.md | sort -u | wc -l
grep -cE '^\| (✅|🔁) ' docs/curriculum/30-finish.md
```
