"""
문제: 피자 나눠 먹기 (2)
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120815
유형: 수학
소요 시간: 4분
결과: 성공
접근 방법: 최소 공배수를 구해야 하므로 math 모듈의 lcm()을 사용한다.
시간복잡도: O(log min(n, 6))
"""

# 1. n과 6의 최소 공배수를 구한다.
# 2. 구한 최소 공배수를 6으로 나눠 결과값을 반환한다.
import math


def solution(n):
    return math.lcm(n, 6) // 6
