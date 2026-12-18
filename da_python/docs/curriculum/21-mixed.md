# 21. 섞어 풀기

> 먼저 끝낼 파일: 20 조합 문제

실제 면접처럼 어떤 패턴인지 알려 주지 않는다. 순서도 무작위다.

1. 코드를 쓰기 전에 풀이 파일 맨 위 주석에 **"패턴: ○○, 근거: △△"**를 먼저 적는다.
2. 다 풀고 나서 표의 "패턴 보기"를 열어 맞혔는지 확인한다. 힌트 판정은 다른 파일과 같다.
3. **최근 10문제 중 패턴을 8개 이상 맞히면** 30 마무리로 넘어간다.
4. 패턴을 틀린 문제는 해당 트랙 개념 요약의 "패턴을 알아보는 신호"에 한 줄을 보태고, `retry.md`에 올린다.
5. 1단계에서 풀지 않고 남은 트랙 예비 문제도 여기서 섞어 풀어도 된다(어느 것이 남을지는 공부해 봐야 알 수 있어 이 표에는 넣지 않았다).

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 2095 | [Delete the Middle Node of a Linked List](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/) | Medium |  |  | <details><summary>패턴 보기</summary>Linked List — 빠른/느린 포인터로 가운데 찾기</details> |
| ⬜ | 154 | [Find Minimum in Rotated Sorted Array II](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/) | Hard |  |  | <details><summary>패턴 보기</summary>Binary Search — 회전된 정렬 배열, 중복 때문에 hi를 한 칸만 줄이는 경우가 있음</details> |
| ⬜ | 120 | [Triangle](https://leetcode.com/problems/triangle/) | Medium |  |  | <details><summary>패턴 보기</summary>2-D DP — 아래 줄에서 위로 올라오며 최솟값</details> |
| ⬜ | 841 | [Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) | Medium |  |  | <details><summary>패턴 보기</summary>Graph — 방=노드, 열쇠=간선 → 전부 방문 가능한지 DFS/BFS</details> |
| ⬜ | 349 | [Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | Easy |  |  | <details><summary>패턴 보기</summary>Array & Hash — '공통 원소'는 집합 교집합</details> |
| ⬜ | 1423 | [Maximum Points You Can Obtain from Cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/) | Medium |  |  | <details><summary>패턴 보기</summary>Sliding Window — 양 끝에서 k장 = 가운데 n-k장 연속 구간의 최소 합</details> |
| ⬜ | 1020 | [Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) | Medium |  |  | <details><summary>패턴 보기</summary>Graph — 격자 + 가장자리에서 시작하는 DFS/BFS</details> |
| ⬜ | 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | Medium |  |  | <details><summary>패턴 보기</summary>Binary Tree — 같은 레벨끼리 연결 → BFS(또는 이미 연결한 next 활용)</details> |
| ⬜ | 1008 | [Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/) | Medium |  |  | <details><summary>패턴 보기</summary>BST — 허용 범위(하한·상한)를 넘기는 재귀</details> |
| ⬜ | 637 | [Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | Easy |  |  | <details><summary>패턴 보기</summary>Binary Tree — '레벨별' → BFS</details> |
| ⬜ | 991 | [Broken Calculator](https://leetcode.com/problems/broken-calculator/) | Medium |  |  | <details><summary>패턴 보기</summary>Greedy — target에서 거꾸로 생각하기</details> |
| ⬜ | 516 | [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) | Medium |  |  | <details><summary>패턴 보기</summary>2-D DP — dp[i][j] 구간 DP (s와 뒤집은 s의 LCS로도 풀림)</details> |
| ⬜ | 1024 | [Video Stitching](https://leetcode.com/problems/video-stitching/) | Medium |  |  | <details><summary>패턴 보기</summary>Intervals + Greedy — 시작점 정렬 후 지금 닿는 범위에서 가장 멀리 가는 구간 고르기</details> |
| ⬜ | 921 | [Minimum Add to Make Parentheses Valid](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/) | Medium |  |  | <details><summary>패턴 보기</summary>Stack — 괄호 짝 맞추기(열린 괄호 개수로 줄일 수 있음)</details> |
| ⬜ | 1029 | [Two City Scheduling](https://leetcode.com/problems/two-city-scheduling/) | Medium |  |  | <details><summary>패턴 보기</summary>Greedy — 두 도시 비용 차이로 정렬</details> |
| ⬜ | 442 | [Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | Medium |  |  | <details><summary>패턴 보기</summary>Array & Hash — 값이 1..n이라 인덱스를 표시 칸으로 쓰거나 집합으로 중복 확인</details> |
| ⬜ | 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | Medium |  |  | <details><summary>패턴 보기</summary>Two Pointers — 단어 단위로 양 끝에서 바꾸기</details> |
| ⬜ | 946 | [Validate Stack Sequences](https://leetcode.com/problems/validate-stack-sequences/) | Medium |  |  | <details><summary>패턴 보기</summary>Stack — push/pop 순서를 그대로 흉내 내기</details> |
| ⬜ | 1079 | [Letter Tile Possibilities](https://leetcode.com/problems/letter-tile-possibilities/) | Medium |  |  | <details><summary>패턴 보기</summary>Backtracking — 가능한 모든 배열의 수, 중복 글자는 개수 기반으로 선택</details> |
| ⬜ | 1642 | [Furthest Building You Can Reach](https://leetcode.com/problems/furthest-building-you-can-reach/) | Medium |  |  | <details><summary>패턴 보기</summary>Heap — 사다리를 가장 큰 높이 차에 쓰도록 크기 k 최소 힙 유지</details> |
| ⬜ | 204 | [Count Primes](https://leetcode.com/problems/count-primes/) | Medium |  |  | <details><summary>패턴 보기</summary>Math — 에라토스테네스의 체</details> |
| ⬜ | 1048 | [Longest String Chain](https://leetcode.com/problems/longest-string-chain/) | Medium |  |  | <details><summary>패턴 보기</summary>1-D DP — 길이순 정렬 + dp[단어]</details> |
| ⬜ | 2130 | [Maximum Twin Sum of a Linked List](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | Medium |  |  | <details><summary>패턴 보기</summary>Linked List — 가운데 찾기 + 뒤쪽 절반 뒤집기</details> |
| ⬜ | 740 | [Delete and Earn](https://leetcode.com/problems/delete-and-earn/) | Medium |  |  | <details><summary>패턴 보기</summary>1-D DP — 값별 합계로 바꾸면 House Robber와 같음</details> |
| ⬜ | 80 | [Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) | Medium |  |  | <details><summary>패턴 보기</summary>Two Pointers — 정렬됨 + 제자리 수정 → 읽기·쓰기 포인터</details> |
| ⬜ | 389 | [Find the Difference](https://leetcode.com/problems/find-the-difference/) | Easy |  |  | <details><summary>패턴 보기</summary>Bit — 두 문자열의 모든 글자를 XOR</details> |
| ⬜ | 820 | [Short Encoding of Words](https://leetcode.com/problems/short-encoding-of-words/) | Medium |  |  | <details><summary>패턴 보기</summary>Trie — 다른 단어의 끝부분(접미사)인지 → 뒤집은 단어로 트라이</details> |
| ⬜ | 1493 | [Longest Subarray of 1's After Deleting One Element](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/) | Medium |  |  | <details><summary>패턴 보기</summary>Sliding Window — 0을 최대 1개까지 허용하는 가장 긴 창</details> |
| ⬜ | 216 | [Combination Sum III](https://leetcode.com/problems/combination-sum-iii/) | Medium |  |  | <details><summary>패턴 보기</summary>Backtracking — 조합 + 합 조건으로 가지치기</details> |
| ⬜ | 1845 | [Seat Reservation Manager](https://leetcode.com/problems/seat-reservation-manager/) | Medium |  |  | <details><summary>패턴 보기</summary>Heap — '가장 작은 번호부터 배정' → 최소 힙</details> |
| ⬜ | 275 | [H-Index II](https://leetcode.com/problems/h-index-ii/) | Medium |  |  | <details><summary>패턴 보기</summary>Binary Search — 정렬됨 + O(log n) 요구, 조건이 한 번만 바뀜</details> |
