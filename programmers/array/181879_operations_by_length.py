"""
문제: 길이에 따른 연산
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181879
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: sum()과 math.prod() 사용한다.
시간복잡도: O(N)
"""

import math


def solution(num_list):
    if len(num_list) >= 11:
        return sum(num_list)
    else:
        return math.prod(num_list)
