"""
문제: 구슬을 나누는 경우의 수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120840
유형: 수학
소요 시간: 15분 초과 → 2분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 조합 함수 사용
시간복잡도: O(N)
"""

# 1. 조합을 활용해 balls를 뽑아 share에게 나눠주는 경우의 수를 반환한다.
import math


def solution(balls, share):
    return math.comb(balls, share)
