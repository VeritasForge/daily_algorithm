# 06. Linked List

> 먼저 끝낼 트랙: 02 Two Pointers

## 개념 요약

### 무엇이고 언제 쓰나

각 노드가 값과 **다음 노드를 가리키는 포인터**를 가진 자료구조다. 인덱스로 바로 갈 수 없어 접근은 O(n)이지만, 위치를 알면 삽입·삭제가 O(1)이다. 문제의 대부분은 **포인터를 어떤 순서로 바꾸는지**가 전부다. 이 레포의 `src/common/linked_list.py`의 `ListNode`, `create_linked_list`, `create_list`를 쓴다.

### 패턴을 알아보는 신호

- 머리(head)가 바뀔 수 있다(삭제·병합) → 더미(dummy) 노드를 앞에 하나 둔다
- 가운데 찾기, 순환 찾기, 끝에서 n번째 → 빠른/느린 포인터(fast는 두 칸, slow는 한 칸)
- 뒤집기 → `prev`, `cur`, `nxt` 세 포인터
- 회문 검사, 재배열 → 가운데 찾기 + 뒤쪽 절반 뒤집기 + 합치기

### 템플릿

```python
class Node:
    def __init__(self, val: int = 0, next: "Node | None" = None):
        self.val, self.next = val, next


def reverse(head: Node | None) -> Node | None:
    prev = None
    cur = head
    while cur:
        nxt = cur.next      # 1) 다음 노드를 잃어버리기 전에 저장
        cur.next = prev     # 2) 방향을 뒤집음
        prev, cur = cur, nxt
    return prev


def middle(head: Node | None) -> Node | None:
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow             # 짝수 길이면 가운데 두 개 중 뒤쪽
```

### 비유

**기차**다. 각 칸은 다음 칸과의 연결 고리만 알고 있다. 칸을 떼고 붙일 때는 연결 고리를 바꾸는 순서가 틀리면 뒤쪽 기차를 통째로 잃어버린다(위 템플릿의 1번).

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 707 | [Design Linked List](https://leetcode.com/problems/design-linked-list/) | 직접 구현 |  | 재 |  |
| ⬜ | 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | G | 재 |  |
| ⬜ | 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | G | 재 |  |
| ⬜ | 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | G | 재 |  |
| ⬜ | 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | G | 재 |  |
| ⬜ | 234 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy | G | 재 |  |
| ⬜ | 203 | [Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements/) | Easy 예비 |  | 재 |  |
| ⬜ | 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy 예비 |  | 재 |  |
| ⬜ | 160 | [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Easy 예비 |  | 재 |  |
| ⬜ | 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | G |  |  |
| ⬜ | 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | G |  |  |
| ⬜ | 24 | [Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/) | Medium | G |  |  |
| ⬜ | 61 | [Rotate List](https://leetcode.com/problems/rotate-list/) | Medium | G |  |  |
| ⬜ | 328 | [Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/) | Medium | G |  |  |
| ⬜ | 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | G |  |  |
| ⬜ | 148 | [Sort List](https://leetcode.com/problems/sort-list/) | Medium | G |  |  |
| ⬜ | 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | G |  |  |
| ⬜ | 92 | [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Medium 예비 |  |  |  |
| ⬜ | 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium 예비 |  |  |  |
| ⬜ | 86 | [Partition List](https://leetcode.com/problems/partition-list/) | Medium 예비 |  |  |  |
| ⬜ | 1472 | [Design Browser History](https://leetcode.com/problems/design-browser-history/) | Medium 예비 |  |  |  |
| ⬜ | 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | G |  |  |
| ⬜ | 1206 | [Design Skiplist](https://leetcode.com/problems/design-skiplist/) | Hard |  |  |  |
