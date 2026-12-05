"""
문제: 수열과 구간 쿼리 3
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181924
유형: 반복문
소요 시간: 3분
결과: 성공
접근 방법: for문을 사용하여 쿼리를 수행한다.
시간복잡도: O(N)
"""


# 1. queries의 원소인 query를 i, j로 순회한다.
# 2. arr의 i번째 원소와 j번째 원소를 서로 바꾼다.
# 3. arr를 반환한다.
def solution(arr, queries):
    for i, j in queries:
        arr[i], arr[j] = arr[j], arr[i]

    return arr
