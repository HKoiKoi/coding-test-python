"""
문제: 나이 출력
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120820
유형: 수학
소요 시간: 1분
결과: 성공
접근 방법: 년도에서 나이를 뺀 후 1을 더하면 출생 년도를 찾을 수 있다.
시간복잡도: O(1)
"""


def solution(age):
    return 2022 - age + 1
