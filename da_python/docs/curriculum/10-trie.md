# 10. Trie

> 먼저 끝낼 트랙: 07 Binary Tree

## 개념 요약

### 무엇이고 언제 쓰나

트라이(Trie)는 문자열을 **글자 단위로 나무에 저장**해서, 접두어(prefix)를 공유하는 단어들을 한 경로에 모은다. 단어 길이 L에 대해 넣기·찾기·접두어 확인이 O(L)이다.

### 패턴을 알아보는 신호

- "~로 시작하는 단어가 있나", 자동 완성, 검색어 추천 → 트라이
- 단어 여러 개를 한꺼번에 격자·문장에서 찾기 → 트라이 + DFS(2단계 조합 문제)
- 와일드카드 `.` 검색 → 트라이 + 분기마다 DFS
- 두 수의 XOR 최대 → 숫자를 비트 단위로 트라이에(Bit 트랙과 연결)

### 템플릿

```python
class Trie:
    def __init__(self) -> None:
        self.children: dict[str, "Trie"] = {}
        self.is_end = False

    def insert(self, word: str) -> None:
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
        node.is_end = True

    def _walk(self, s: str) -> "Trie | None":
        node: Trie | None = self
        for ch in s:
            node = node.children.get(ch) if node else None
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
```

이 트랙은 Easy 문제가 거의 없어서 직접 구현 다음에 바로 Medium부터 시작한다.

### 비유

**사전**의 색인 탭이다. "c" 탭 → "ca" 칸 → "cat" 단어로 내려가며, "ca"까지만 가도 그 아래에 있는 단어 묶음을 한 번에 얻는다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | 직접 구현 | G |  |  |
| ⬜ | 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | G |  |  |
| ⬜ | 648 | [Replace Words](https://leetcode.com/problems/replace-words/) | Medium |  |  |  |
| ⬜ | 1268 | [Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium |  |  |  |
| ⬜ | 677 | [Map Sum Pairs](https://leetcode.com/problems/map-sum-pairs/) | Medium |  |  |  |
| ⬜ | 720 | [Longest Word in Dictionary](https://leetcode.com/problems/longest-word-in-dictionary/) | Medium |  |  |  |
| ⬜ | 2707 | [Extra Characters in a String](https://leetcode.com/problems/extra-characters-in-a-string/) | Medium 예비 |  |  |  |
| ⬜ | 421 | [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Medium 예비 |  |  |  |
| ⬜ | 676 | [Implement Magic Dictionary](https://leetcode.com/problems/implement-magic-dictionary/) | Medium 예비 |  |  |  |
| ⬜ | 745 | [Prefix and Suffix Search](https://leetcode.com/problems/prefix-and-suffix-search/) | Hard | G |  | 대체: Design In-Memory File System |
| ⬜ | 1032 | [Stream of Characters](https://leetcode.com/problems/stream-of-characters/) | Hard |  |  |  |
| ⬜ | 1707 | [Maximum XOR With an Element From Array](https://leetcode.com/problems/maximum-xor-with-an-element-from-array/) | Hard 예비 |  |  |  |
| ⬜ | 3045 | [Count Prefix and Suffix Pairs II](https://leetcode.com/problems/count-prefix-and-suffix-pairs-ii/) | Hard 예비 |  |  |  |
| ⬜ | 1178 | [Number of Valid Words for Each Puzzle](https://leetcode.com/problems/number-of-valid-words-for-each-puzzle/) | Hard 예비 |  |  |  |
