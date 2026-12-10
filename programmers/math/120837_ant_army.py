"""
문제: 개미 군단
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120837
유형: 수학
소요 시간: 4분
결과: 성공
접근 방법: 정수 나눗셈과 나머지 연산 사용
시간복잡도: O(1)
"""


def solution(hp):
    return (hp // 5) + ((hp % 5) // 3) + ((hp % 5) % 3)
