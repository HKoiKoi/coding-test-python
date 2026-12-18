"""
문제: n보다 커질 때까지 더하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181884
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: 합이 n보다 크지 않을 때까지 더하기
시간복잡도: O(N)
"""


def solution(numbers, n):
    answer = 0
    idx = 0

    while answer <= n:
        answer += numbers[idx]
        idx += 1

    return answer
