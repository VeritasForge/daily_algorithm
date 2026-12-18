# 자료구조·알고리즘 커리큘럼

AI 없이 자료구조·알고리즘을 직접 짜는 힘을 되찾고, Grind 169 전부를 스스로 풀 수 있게 되는 것이 목표다.
주제별로 쉬운 문제부터 차례로 쌓은 뒤(1단계), 주제를 섞은 문제로 넘어가고(2단계), 마지막에 처음 보는 문제로 실력을 확인한다(3단계).
**완료 조건**: Grind 169(무료 157개 + 유료 12개 대신 넣은 무료 문제 12개, 표의 `G`) 전부와 30 마무리의 처음 보는 50문제 전부를 힌트 없이 한 번 이상 성공.

## 순서

파일 번호 순서대로 푼다. 각 트랙 파일의 문제 표는 위에서 아래가 푸는 순서다.

```
01 Array&Hash ─┬▶ 02 Two Pointers ─┬▶ 03 Sliding Window
               │                   ├▶ 05 Binary Search ─┐
               │                   └▶ 06 Linked List ───┴▶ 07 Binary Tree ─▶ 08 BST
               └▶ 04 Stack&Queue
07 Binary Tree ─┬▶ 09 Heap ─┬▶ 13 Intervals
                │           └▶ 14 Greedy
                ├▶ 10 Trie
                └▶ 11 Backtracking ─┬▶ 12 Graph ──────────┐
                                    └▶ 15 1-D DP ─┬───────┴▶ 16 2-D DP ─┐
                                                  └▶ 17 Bit ────────────┴▶ 18 Math&Matrix
01~18 전부 ─▶ 20 조합 문제 ─▶ 21 섞어 풀기 ─▶ 30 마무리
```

화살표는 "앞 트랙을 끝내야 뒤 트랙을 풀 수 있다"는 뜻이다(NeetCode Roadmap의 선행 관계를 따름).

## 규칙

- **트랙 시작**: 개념 요약을 읽고, 맨 위의 직접 구현 또는 대표 문제를 빈 파일에서 푼다.
- **다음 레벨로**: 힌트 없이 **연속 3문제 성공**하면 다음 레벨(Easy → Medium → Hard)로 넘어간다. 본 문제를 다 풀기 전에 넘어가도 되고, 본 문제를 다 풀었는데 못 채웠으면 그 레벨의 예비 문제를 푼다. 예비 문제까지 다 풀어도 못 채웠으면(문제가 적은 레벨 포함) 개념 요약을 다시 읽고 다음 레벨로 넘어간다. 실패한 문제는 `retry.md`가 챙긴다. 시간 제한은 없다.
- **트랙 끝**: 마지막 레벨(Hard, Hard가 없는 트랙은 Medium)을 위 기준으로 넘어가면 그 트랙을 끝낸 것이다.
- **힌트를 보면 실패(❌)**: AI에게 묻기, Editorial·Discuss·해설 영상, LeetCode의 Hint 버튼·Topics 태그.
- **실패가 아닌 것**: 트랙 개념 요약 다시 보기, Python 문법을 **공식 문서**에서 확인, 직접 디버깅.
- **실패한 문제**: `retry.md`에 적고 2~3일 뒤 빈 파일에서 다시 푼다. 성공하면 🔁.
- **재도전(표의 `재`)**: 레포에 예전 풀이가 있는 문제. `/go <문제 URL>`로 소스를 빈 함수로 되돌리고(테스트는 그대로) 풀고 나서 `git diff`로 예전 풀이와 비교한다.

## 상태 기호

⬜ 아직 안 품 · ✅ 힌트 없이 성공 · ❌ 힌트를 봄(`retry.md`로) · 🔁 다시 풀어서 성공

## 진행 현황 세기 (`da_python`에서 실행)

```bash
grep -cE '^\| (✅|🔁) ' docs/curriculum/*.md
grep -hE '^\| (✅|🔁) .*\| G \|' docs/curriculum/*.md | sort -u | wc -l
```

첫 줄은 파일별 성공 수, 둘째 줄은 Grind 169 중 성공한 수다.

## 참고한 커리큘럼

[NeetCode Roadmap](https://neetcode.io/roadmap) (트랙 선행 관계) · [Tech Interview Handbook](https://techinterviewhandbook.org/algorithms/introduction) (주제 구성) · [Grind 169](https://www.techinterviewhandbook.org/grind75?mode=all) · [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/) · [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/) · [LeetCode Top 100 Liked](https://leetcode.com/studyplan/top-100-liked/) · [NeetCode 250](https://neetcode.io/practice) (3단계 문제) · [Sean Prashad LeetCode Patterns](https://github.com/seanprashad/leetcode-patterns) (같은 패턴을 묶어 반복하는 원칙)
