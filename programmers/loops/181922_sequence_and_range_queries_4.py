"""
문제: 수열과 구간 쿼리 4
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181922
유형: 반복문
소요 시간: 9분
결과: 성공
접근 방법: k가 0일 때 로직도 추가한다.
시간복잡도: O(N * K)
"""


# 1. queries의 각 원소를 s, e, k로 순회한다.
# 2. 만약 k가 0이면 s가 0일 때만 arr[0]에 1을 더하고 다음 쿼리로 넘어간다.
# 3. s, e 범위를 순회한다.
# 4. s와 e 사이의 숫자가 k의 배수이면 arr의 원소에 1을 더한다.
# 5. arr를 반환한다.
def solution(arr, queries):
    for s, e, k in queries:
        if k == 0:
            if s == 0:
                arr[0] += 1
            continue

        for i in range(s, e + 1):
            if i % k == 0:
                arr[i] += 1

    return arr
