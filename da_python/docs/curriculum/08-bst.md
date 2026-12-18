# 08. Binary Search Tree

> 먼저 끝낼 트랙: 07 Binary Tree

## 개념 요약

### 무엇이고 언제 쓰나

이진 탐색 트리(BST)는 모든 노드에서 **왼쪽 서브트리 < 나 < 오른쪽 서브트리**가 성립하는 트리다. 그래서 찾기·넣기가 트리 높이만큼(균형이면 O(log n)) 걸리고, **중위 순회하면 정렬된 순서**가 나온다.

### 패턴을 알아보는 신호

- 값 찾기·넣기·지우기 → 비교해서 한쪽으로만 내려감
- "k번째로 작은 값", "정렬된 순서로", "두 노드 값 차이의 최솟값" → 중위 순회
- "BST가 맞는지 검증" → 노드마다 허용 범위(하한, 상한)를 넘겨 줌. 부모하고만 비교하면 틀린다
- 두 노드의 공통 조상 → 두 값이 갈라지는 첫 노드

### 템플릿

```python
class BNode:
    def __init__(self, val: int, left: "BNode | None" = None, right: "BNode | None" = None):
        self.val, self.left, self.right = val, left, right


def insert(root: BNode | None, val: int) -> BNode:
    if root is None:
        return BNode(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root


def inorder(root: BNode | None) -> list[int]:
    return inorder(root.left) + [root.val] + inorder(root.right) if root else []


def is_valid(root: BNode | None, lo: float = float("-inf"), hi: float = float("inf")) -> bool:
    if root is None:
        return True
    if not lo < root.val < hi:
        return False
    return is_valid(root.left, lo, root.val) and is_valid(root.right, root.val, hi)
```

이 트랙은 Hard 없이 Easy·Medium만 있는 작은 트랙이다.

### 비유

**스무고개 숫자 맞히기**다. "이것보다 작아?"라는 질문 한 번에 후보가 한쪽으로 몰린다. Binary Search 트랙의 이분 탐색을 나무 모양으로 저장해 둔 것이라고 보면 된다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 701 | [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | 직접 구현 |  |  | BST 삽입 직접 구현 |
| ⬜ | 700 | [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Easy |  |  |  |
| ⬜ | 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Easy | G | 재 |  |
| ⬜ | 938 | [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) | Easy |  |  |  |
| ⬜ | 653 | [Two Sum IV - Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/) | Easy |  |  |  |
| ⬜ | 530 | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/) | Easy |  |  |  |
| ⬜ | 501 | [Find Mode in Binary Search Tree](https://leetcode.com/problems/find-mode-in-binary-search-tree/) | Easy 예비 |  |  |  |
| ⬜ | 897 | [Increasing Order Search Tree](https://leetcode.com/problems/increasing-order-search-tree/) | Easy 예비 |  |  |  |
| ⬜ | 783 | [Minimum Distance Between BST Nodes](https://leetcode.com/problems/minimum-distance-between-bst-nodes/) | Easy 예비 |  |  |  |
| ⬜ | 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | G |  |  |
| ⬜ | 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | G |  |  |
| ⬜ | 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | G | 재 |  |
| ⬜ | 450 | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Medium | G |  | 대체: Inorder Successor in BST |
| ⬜ | 669 | [Trim a Binary Search Tree](https://leetcode.com/problems/trim-a-binary-search-tree/) | Medium |  |  |  |
| ⬜ | 538 | [Convert BST to Greater Tree](https://leetcode.com/problems/convert-bst-to-greater-tree/) | Medium |  |  |  |
| ⬜ | 1382 | [Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree/) | Medium 예비 |  |  |  |
| ⬜ | 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Medium 예비 |  |  |  |
| ⬜ | 96 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | Medium 예비 |  |  |  |
| ⬜ | 449 | [Serialize and Deserialize BST](https://leetcode.com/problems/serialize-and-deserialize-bst/) | Medium 예비 |  |  |  |
