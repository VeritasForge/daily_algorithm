"""
257. Binary Tree Paths
https://leetcode.com/problems/binary-tree-paths/

Difficulty: Easy

문제 설명:
    이진 트리의 루트가 주어졌을 때, 루트에서 리프(자식이 없는 노드)까지의
    모든 경로를 반환합니다. 경로는 "1->2->5" 형태의 문자열로 표현되며,
    경로 반환 순서는 상관없습니다.

    예제 1:
        Input: root = [1,2,3,null,5]
        Output: ["1->2->5","1->3"]
        설명: 루트 1에서 시작하여
              - 왼쪽(2) → 오른쪽(5) → 리프 경로: "1->2->5"
              - 오른쪽(3) → 리프 경로: "1->3"

    예제 2:
        Input: root = [1]
        Output: ["1"]
        설명: 루트 자신이 리프인 경우

제약 조건:
    - 트리의 노드 개수: [1, 100]
    - 노드 값: -100 <= Node.val <= 100
"""

from collections import deque

from src.common.tree import TreeNode


def binary_tree_paths(root: TreeNode | None) -> list[str]:
    if root is None:
        return []

    q: deque[tuple[TreeNode | None, str]] = deque([(root, str(root.val))])
    res: list[str] = []

    while q:
        curr, path = q.pop()
        if curr is None:
            continue

        if curr.left is None and curr.right is None:
            res.append(path)
        else:
            for node in (curr.left, curr.right):
                if node is not None:
                    q.append((node, f"{path}->{node.val}"))

    return res


# def binary_tree_paths(root: TreeNode | None) -> list[str]:
#     if root is None:
#         return []
#
#     res: list[str] = []
#     stack: list[tuple[TreeNode | None, str]] = [(root, f"{root.val}")]
#
#     while stack:
#         curr, path = stack.pop()
#         if curr is None:
#             continue
#
#         if curr.left is None and curr.right is None:
#             res.append(path)
#         else:
#             if curr.right is not None:
#                 stack.append((curr.right, f"{path}->{curr.right.val}"))
#             if curr.left is not None:
#                 stack.append((curr.left, f"{path}->{curr.left.val}"))
#
#     return res


# def binary_tree_paths(root: TreeNode | None) -> list[str]:
#     """
#     이진 트리의 모든 루트-to-리프 경로를 찾습니다.
#
#     Args:
#         root: 이진 트리의 루트 노드
#
#     Returns:
#         루트에서 각 리프까지의 경로를 문자열 리스트로 반환
#
#     시간복잡도: O(n) - 모든 노드를 정확히 한 번 방문
#     공간복잡도: O(h) - 재귀 스택 깊이 (h는 트리의 높이)
#                       최악의 경우 O(n) (편향 트리)
#     """
#     res = []
#
#     def traverse(curr: TreeNode | None, path: list) -> None:
#         if curr is None:
#             return
#
#         path.append(str(curr.val))
#         if curr.left is None and curr.right is None:
#             res.append("->".join(path))
#         else:
#             traverse(curr.left, path)
#             traverse(curr.right, path)
#
#         path.pop()
#
#     traverse(root, [])
#     return res
