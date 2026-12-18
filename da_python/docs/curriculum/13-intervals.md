# 13. Intervals

> 먼저 끝낼 트랙: 09 Heap / Priority Queue

## 개념 요약

### 무엇이고 언제 쓰나

구간 `[start, end]` 여러 개를 다루는 문제다. 거의 언제나 **시작점(또는 끝점) 기준으로 정렬**한 뒤 한 번 훑으며, 앞 구간과 겹치는지(`next.start <= cur.end`)만 판단하면 된다. 정렬이 O(n log n), 훑기가 O(n)이다.

### 패턴을 알아보는 신호

- "겹치는 구간을 합쳐라", "새 구간을 끼워 넣어라" → 시작점 정렬 + 병합
- "겹치지 않게 최소 몇 개를 지워라", "화살 몇 발" → **끝점** 정렬 + 그리디(끝이 빠른 것부터 고름)
- "동시에 열린 회의실이 최대 몇 개" → 시작·끝을 이벤트로 나눠 정렬하거나, 끝 시간을 담은 최소 힙(Heap 트랙)
- 두 구간 목록의 교집합 → 두 포인터

### 템플릿

```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    merged: list[list[int]] = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:          # 앞 구간과 겹치면
            merged[-1][1] = max(merged[-1][1], end)    # 끝을 늘려 합친다
        else:
            merged.append([start, end])
    return merged
```

이 트랙은 Easy 문제가 적어서 Easy가 3문제뿐이다.

### 비유

**회의실 예약표**다. 예약을 시작 시간 순으로 늘어놓으면, 바로 앞 예약이 끝나기 전에 다음 예약이 시작되는지만 보면 충돌을 다 찾을 수 있다.

## 문제

위에서 아래 순서로 푼다. 예비 문제는 그 레벨에서 "힌트 없이 연속 3문제 성공"을 채우지 못했을 때만 푼다.
`G`는 Grind 169 문제(완료 조건), `재`는 레포에 예전 풀이가 있어 `/go`로 다시 푸는 문제다.

| 상태 | 번호 | 제목 | 레벨 | Grind | 재도전 | 메모 |
|---|---|---|---|---|---|---|
| ⬜ | 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | 대표 | G |  |  |
| ⬜ | 2446 | [Determine if Two Events Have Conflict](https://leetcode.com/problems/determine-if-two-events-have-conflict/) | Easy | G |  | 대체: Meeting Rooms |
| ⬜ | 495 | [Teemo Attacking](https://leetcode.com/problems/teemo-attacking/) | Easy |  |  |  |
| ⬜ | 1450 | [Number of Students Doing Homework at a Given Time](https://leetcode.com/problems/number-of-students-doing-homework-at-a-given-time/) | Easy |  |  |  |
| ⬜ | 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | G |  |  |
| ⬜ | 435 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | G |  |  |
| ⬜ | 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium |  |  |  |
| ⬜ | 2406 | [Divide Intervals Into Minimum Number of Groups](https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/) | Medium | G |  | 대체: Meeting Rooms II |
| ⬜ | 986 | [Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | Medium | G |  | 대체: Employee Free Time |
| ⬜ | 1288 | [Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Medium 예비 |  |  |  |
| ⬜ | 729 | [My Calendar I](https://leetcode.com/problems/my-calendar-i/) | Medium 예비 |  |  |  |
| ⬜ | 3169 | [Count Days Without Meetings](https://leetcode.com/problems/count-days-without-meetings/) | Medium 예비 |  |  |  |
| ⬜ | 1851 | [Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/) | Hard |  |  |  |
| ⬜ | 2402 | [Meeting Rooms III](https://leetcode.com/problems/meeting-rooms-iii/) | Hard |  |  |  |
| ⬜ | 352 | [Data Stream as Disjoint Intervals](https://leetcode.com/problems/data-stream-as-disjoint-intervals/) | Hard 예비 |  |  |  |
| ⬜ | 732 | [My Calendar III](https://leetcode.com/problems/my-calendar-iii/) | Hard 예비 |  |  |  |
| ⬜ | 715 | [Range Module](https://leetcode.com/problems/range-module/) | Hard 예비 |  |  |  |
