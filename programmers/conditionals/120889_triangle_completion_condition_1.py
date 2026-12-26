"""
문제: 삼각형의 완성조건 (1)
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120889
유형: 조건문
소요 시간: 6분
결과: 성공
접근 방법: 문제 그대로 구현한다.
시간복잡도: O(1)
"""


def solution(sides):
    max_side = sides[0]
    max_index = 0

    for i, side in enumerate(sides):
        if max_side < side:
            max_side = side
            max_index = i

    sum_sides = sum(side for i, side in enumerate(sides) if max_index != i)

    return 1 if sum_sides > max_side else 2
