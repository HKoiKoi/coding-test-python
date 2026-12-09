"""
문제: 각도기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120829
유형: 조건문
소요 시간: 2분
결과: 성공
접근 방법: 문제에 맞춰 분기한다.
시간복잡도: O(1)
"""


def solution(angle):
    if angle == 90:
        return 2
    elif angle == 180:
        return 4
    elif angle < 90:
        return 1
    else:
        return 3


ww
