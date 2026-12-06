"""
문제: 아이스 아메리카노
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120819
유형: 수학
소요 시간: 2분
결과: 성공
접근 방법: 나눈 값과 몫을 잔의 수와 거스름 돈으로 매칭한다.
시간복잡도: O(1)
"""


def solution(money):
    return [money // 5500, money % 5500]
