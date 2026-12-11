"""
문제: 배열 만들기 1
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181901
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: k부터 n까지 k를 더해가며 리스트로 만든다.
시간복잡도: O(N)
"""


def solution(n, k):
    return list(range(k, n + 1, k))
