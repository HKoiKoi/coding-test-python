"""
문제: 점의 위치 구하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120841
유형: 조건문
소요 시간: 2분
결과: 성공
접근 방법: if문 사용
시간복잡도: O(1)
"""


def solution(dot):
    if dot[0] > 0:
        if dot[1] > 0:
            return 1
        else:
            return 4
    else:
        if dot[1] > 0:
            return 2
        else:
            return 3
