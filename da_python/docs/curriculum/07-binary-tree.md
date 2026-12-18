# 07. Binary Tree

> 먼저 끝낼 트랙: 05 Binary Search · 06 Linked List

## 개념 요약

### 먼저: 재귀

재귀 함수는 세 가지만 정하면 된다. ① **기저 조건**: 더 쪼갤 수 없을 때 바로 답한다(`if node is None: return 0`). ② **작은 문제의 답을 믿는다**: 왼쪽·오른쪽 서브트리의 답은 이미 구해졌다고 가정한다. ③ **합친다**: 두 답으로 지금 노드의 답을 만든다. 호출이 어떻게 펼쳐지는지 머릿속으로 끝까지 따라가려 하지 않는 것이 요령이다.

### 무엇이고 언제 쓰나

각 노드가 자식을 최대 두 개 가지는 구조다. 이 레포의 `src/common/tree.py`의 `TreeNode`, `list_to_tree`를 쓴다.

- **DFS(깊이 우선, 재귀)**: 높이, 지름, 경로 합, 두 트리 비교 등 "서브트리의 답으로 내 답을 만드는" 문제
- **BFS(너비 우선, 큐)**: 레벨별 처리, 오른쪽에서 본 모습, 지그재그 순회
- 순회 순서: 전위(나 → 왼 → 오), 중위(왼 → 나 → 오), 후위(왼 → 오 → 나)

### 패턴을 알아보는 신호

- "깊이", "높이", "균형", "지름" → 후위 순회로 서브트리 높이를 올려 보냄
- "레벨", "층", "가장 오른쪽" → BFS로 한 층씩
- 루트에서 리프까지의 경로 → 내려가면서 값을 넘기는 DFS
- 두 노드의 공통 조상 → 양쪽 서브트리에서 찾았는지를 올려 보냄

### 템플릿

```python
from collections import deque


class TNode:
    def __init__(self, val: int = 0, left: "TNode | None" = None, right: "TNode | None" = None):
        self.val, self.left, self.right = val, left, right


def max_depth(node: TNode | None) -> int:
    if node is None:                                          # ① 기저 조건
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))  # ②③


def level_order(root: TNode | None) -> list[list[int]]:
    if root is None:
        return []
    result, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):           # 지금 큐에 든 것이 한 층
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        result.append(level)
    return result
```

### 비유

**가계도**다. "우리 집안에서 가장 긴 대(代)는?"을 물으면, 각 자녀에게 "네 아래로 몇 대냐"를 물어 가장 큰 값에 1을 더하면 된다. 자녀가 그 답을 어떻게 구했는지는 묻지 않는다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 94 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal/) | 직접 구현 |  | 재 | 재귀 버전과 스택 버전 둘 다 |
| ⬜ | 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/) | Easy |  | 재 |  |
| ⬜ | 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal/) | Easy |  | 재 |  |
| ⬜ | 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | G | 재 |  |
| ⬜ | 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | G | 재 |  |
| ⬜ | 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | G | 재 |  |
| ⬜ | 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy | G | 재 |  |
| ⬜ | 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | G | 재 |  |
| ⬜ | 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | G | 재 |  |
| ⬜ | 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Easy | G |  |  |
| ⬜ | 112 | [Path Sum](https://leetcode.com/problems/path-sum/) | Easy 예비 |  | 재 |  |
| ⬜ | 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy 예비 |  | 재 |  |
| ⬜ | 257 | [Binary Tree Paths](https://leetcode.com/problems/binary-tree-paths/) | Easy 예비 |  | 재 |  |
| ⬜ | 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | G |  |  |
| ⬜ | 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | G |  |  |
| ⬜ | 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium | G |  |  |
| ⬜ | 222 | [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/) | Medium |  | 재 |  |
| ⬜ | 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | G |  |  |
| ⬜ | 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) | Medium | G |  |  |
| ⬜ | 437 | [Path Sum III](https://leetcode.com/problems/path-sum-iii/) | Medium | G |  |  |
| ⬜ | 662 | [Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/) | Medium | G |  |  |
| ⬜ | 863 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Medium | G |  |  |
| ⬜ | 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Medium 예비 |  |  |  |
| ⬜ | 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | Medium 예비 |  |  |  |
| ⬜ | 129 | [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) | Medium 예비 |  |  |  |
| ⬜ | 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | G |  |  |
| ⬜ | 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | G |  |  |
| ⬜ | 968 | [Binary Tree Cameras](https://leetcode.com/problems/binary-tree-cameras/) | Hard 예비 |  |  |  |
| ⬜ | 987 | [Vertical Order Traversal of a Binary Tree](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/) | Hard 예비 |  |  |  |
| ⬜ | 1373 | [Maximum Sum BST in Binary Tree](https://leetcode.com/problems/maximum-sum-bst-in-binary-tree/) | Hard 예비 |  |  |  |
