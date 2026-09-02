import pytest

from src.common.tree import list_to_tree
from src.leetcode.binary_tree_paths_257 import binary_tree_paths


@pytest.mark.parametrize(
    "values, expected",
    [
        # ===== LeetCode 기본 예제 =====
        # 트리 구조:       1
        #                /   \
        #               2     3
        #                \
        #                 5
        ([1, 2, 3, None, 5], ["1->2->5", "1->3"]),
        # 루트만 존재하는 경우
        ([1], ["1"]),
        # ===== 보강 - 엣지 케이스: 값의 경계 =====
        # 최솟값 -100
        ([-100], ["-100"]),
        # 최댓값 100
        ([100], ["100"]),
        # 음수와 양수 혼합
        ([-50, -25, 50], ["-50->-25", "-50->50"]),
        # ===== 보강 - 엣지 케이스: 편향 트리 =====
        # 왼쪽으로만 뻗은 트리
        ([1, 2], ["1->2"]),
        # 오른쪽으로만 뻗은 트리
        ([1, None, 2], ["1->2"]),
        # 왼쪽 연쇄
        ([1, 2, None, 3], ["1->2->3"]),
        # ===== 보강 - 추가 검증: 완전 이진 트리 =====
        # 트리 구조:       1
        #              /       \
        #            2           3
        #          /   \       /   \
        #         4     5     6     7
        (
            [1, 2, 3, 4, 5, 6, 7],
            ["1->2->4", "1->2->5", "1->3->6", "1->3->7"],
        ),
        # ===== 보강 - 추가 검증: 중복 값 =====
        # 서로 다른 노드이지만 동일한 값을 가짐
        ([1, 1, 1], ["1->1", "1->1"]),
        # ===== 보강 - 추가 검증: 깊은 트리 =====
        # 깊이가 있는 경로 여러 개
        ([1, 2, 3, None, 5, None, 7], ["1->2->5", "1->3->7"]),
    ],
)
def test_binary_tree_paths(values: list[int | None], expected: list[str]):
    """
    루트에서 각 리프까지의 경로를 확인합니다.
    경로 순서는 보장되지 않으므로 sorted()로 비교합니다.
    """
    root = list_to_tree(values)
    assert sorted(binary_tree_paths(root)) == sorted(expected)
