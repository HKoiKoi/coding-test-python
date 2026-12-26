"""
문제: 369게임
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120891
유형: 구현 ⋅ 시뮬레이션
소요 시간: 2분
결과: 성공
접근 방법: for문과 if문을 활용한다.
시간복잡도: O(N)
"""


def solution(order):
    answer = 0

    for n in str(order):
        if n == "3" or n == "6" or n == "9":
            answer += 1

    return answer
