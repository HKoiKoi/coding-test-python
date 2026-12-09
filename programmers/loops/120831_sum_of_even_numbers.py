"""
문제: 짝수의 합
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120831
유형: 반복문
소요 시간: 1분
결과: 성공
접근 방법: sum 사용
시간복잡도: O(N)
"""


def solution(n):
    return sum(range(2, n + 1, 2))
