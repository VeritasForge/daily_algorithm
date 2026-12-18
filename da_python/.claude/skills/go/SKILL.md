---
name: go
description: LeetCode 문제 스캐폴딩 (소스 + 테스트 파일 생성). 이미 푼 문제면 재도전용으로 소스만 빈 함수로 되돌림
argument-hint: <leetcode-url>
allowed-tools: Bash, Read, Write, Glob
disable-model-invocation: true
---

# LeetCode 문제 스캐폴딩

LeetCode URL: $ARGUMENTS

## 작업 순서

### Step 1: URL에서 titleSlug 추출

URL에서 `titleSlug`를 추출합니다.
- `https://leetcode.com/problems/two-sum/` → `two-sum`
- `https://leetcode.com/problems/two-sum/description/` → `two-sum`

### Step 2: GraphQL API로 문제 정보 수집

다음 bash 명령어로 문제 정보를 가져옵니다:

```bash
curl -s -X POST "https://leetcode.com/graphql" \
  -H "Content-Type: application/json" \
  -d '{"query":"query { question(titleSlug: \"<titleSlug>\") { questionId questionFrontendId title titleSlug difficulty content codeSnippets { lang langSlug code } }}"}'
```

응답에서 추출할 정보:
- `questionFrontendId`: 문제 번호 (LeetCode 화면에 보이는 번호. 아래 `{번호}`는 모두 이 값이다)
  - `questionId`는 LeetCode 내부 ID라 화면 번호와 다른 문제가 많다(예: 846 Hand of Straights의 `questionId`는 876). 파일명·검색에 쓰지 않는다
- `title`: 문제 제목
- `difficulty`: 난이도 (Easy/Medium/Hard)
- `content`: 문제 설명 (HTML → 텍스트로 변환)
- `codeSnippets`: `langSlug == "python3"`인 항목에서 함수 시그니처 추출

### Step 2.5: 재도전 모드 판별

기존 파일명은 제목 철자와 다를 수 있으므로(예: 실제 파일 `merge_two_sorted_list_21.py`, 제목으로 만들면 `merge_two_sorted_lists_21.py`) **번호로 찾는다**. Glob으로 `src/leetcode/*_{번호}.py`를 찾는다(`{번호}` = `questionFrontendId`).

- **없으면** 새 문제다. Step 3~5를 그대로 진행한다.
- **있으면** 재도전 모드다. 커리큘럼(`docs/curriculum/`)에서 예전 풀이를 보지 않고 다시 푸는 문제이므로 아래만 하고 끝낸다. Step 5(테스트 생성)는 하지 않는다.
  1. 테스트 파일 `test/leetcode/test_*_{번호}.py`는 **건드리지 않는다**. 읽기만 해서 `from src.leetcode.<모듈> import ...`로 불러오는 이름을 확인한다.
  2. 찾은 기존 소스 파일을 **그 파일명 그대로** 덮어쓴다. 새 파일명을 만들지 않는다. 내용은 Step 3~4와 같은 형식(문제 설명 docstring + 진입 함수/클래스 본문 `raise NotImplementedError`)이되, 진입 함수·클래스 이름은 테스트가 불러오는 이름을 따른다. 예전 변형 풀이 함수(`way1`, `_dfs` 등)는 남기지 않는다.
  3. 테스트가 불러오는 이름 중 새 소스에 없는 것(예: `ListNode`)은 예전 파일의 해당 import 문이나 정의를 그대로 남긴다.
  4. `uv run pytest test/leetcode/test_<...>_{번호}.py`를 실행해 import 오류 없이 `NotImplementedError`로 실패하는지 확인한다. import 오류가 나면 3번을 다시 본다.
  5. 예전 풀이 내용을 출력하거나 설명하지 않는다. "재도전 준비 완료: 다 풀면 `git diff`로 예전 풀이와 비교할 수 있다"고만 알린다.

### Step 3: 함수 시그니처 변환

LeetCode의 `class Solution` 메서드를 일반 함수로 변환합니다:
- `class Solution:` 제거
- `def twoSum(self, ...)` → `def two_sum(...)` (camelCase → snake_case, self 제거)
- Type hint 변환: `List[int]` → `list[int]`, `Optional[TreeNode]` → `TreeNode | None`
- `from typing import ...` 제거

### Step 4: 소스 파일 생성

파일: `src/leetcode/{snake_case_title}_{번호}.py`

```python
"""
{번호}. {제목}
https://leetcode.com/problems/{titleSlug}/

Difficulty: {난이도}

문제 설명:
    {content를 텍스트로 변환하여 정리}

제약 조건:
    {constraints 정리}
"""

# 자료구조 필요시 import

def {함수명}({파라미터}) -> {반환타입}:
    raise NotImplementedError
```

### Step 5: 테스트 파일 생성

파일: `test/leetcode/test_{snake_case_title}_{번호}.py`

- pytest + parametrize 사용
- 자료구조 필요시 헬퍼 함수 import
- 테스트 케이스는 카테고리별 주석과 함께 구성

#### 테스트 케이스 구성 규칙

LeetCode Example만 넣지 말고, 문제의 제약 조건과 특성을 분석하여 테스트 케이스를 보강한다.
**LeetCode 제공 케이스**와 **보강 케이스**는 반드시 주석으로 구분한다.

**보강 케이스 작성 시 고려사항:**
- **엣지 케이스**: 제약 조건의 경계값 (최솟값/최댓값), 빈 입력, 단일 원소, 최소/최대 크기
- **예외 케이스**: 음수, 0, 중복값, 특수한 구조 등 함정이 될 수 있는 입력
- **추가 검증**: 기본 예제에서 다루지 않은 일반적인 True/False 패턴, 대칭/비대칭 변형 등
- **None/null 위치 변형**: 트리/링크드리스트 문제에서 None 위치에 따른 결과 차이

```python
@pytest.mark.parametrize(
    "params, expected",
    [
        # LeetCode 기본 예제
        (...),
        (...),
        # 보강 - 엣지 케이스
        (...),
        # 보강 - 예외 케이스
        (...),
        # 보강 - 추가 검증
        (...),
    ],
)
```

## 파일명 규칙

- snake_case 사용
- 형식: `{문제_제목}_{문제_번호}.py`
- 예: `two_sum_1.py`, `add_two_numbers_2.py`

## 자료구조 import 규칙

필요한 경우에만 `src/common`에서 import:
- LinkedList: `from src.common.linked_list import ListNode, create_linked_list, create_list`
- Tree: `from src.common.tree import TreeNode, list_to_tree, find_node`

---

위 URL의 LeetCode 문제에 대해 소스 파일과 테스트 파일을 생성해주세요. 재도전 모드(Step 2.5)이면 소스 파일만 되돌리고 테스트 파일은 만들지 않습니다.
