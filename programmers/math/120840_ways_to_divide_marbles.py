"""
문제: 구슬을 나누는 경우의 수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120840
유형: 수학
소요 시간: 15분 초과 → 2분(1일) → 1분(3일) → 1분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 조합 메서드 사용
시간복잡도: O(N)
"""

import math


def solution(balls, share):
    return math.comb(balls, share)
