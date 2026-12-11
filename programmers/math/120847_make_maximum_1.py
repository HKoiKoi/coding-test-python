"""
문제: 최댓값 만들기(1)
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120847
유형: 수학
소요 시간: 1분
결과: 성공
접근 방법: 정렬하여 맨 뒤의 두 개의 수를 곱하면 곱의 최댓값이다.
시간복잡도: O(N log N)
"""


def solution(numbers):
    numbers.sort()

    return numbers[-1] * numbers[-2]
