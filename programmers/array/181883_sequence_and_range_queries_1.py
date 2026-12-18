"""
문제: 수열과 구간 쿼리 1
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181883
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: queries를 순회하며 로직을 작성한다.
시간복잡도: O(N * M)
"""


def solution(arr, queries):
    for s, e in queries:
        for i in range(s, e + 1):
            arr[i] += 1

    return arr
