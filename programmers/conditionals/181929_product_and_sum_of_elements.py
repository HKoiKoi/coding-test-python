"""
문제: 원소들의 곱과 합
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181929
유형: 조건문
소요 시간: 5분
결과: 성공
접근 방법: math의 prod 메서드와 기본 내장 메서드인 sum을 활용한다.
시간복잡도: O(N)
"""

# 1. num_list의 모든 원소들의 곱을 구한다.
# 2. num_list의 모든 원소들의 합을 구한 후 제곱한다.
# 3. 만약 곱이 합의 제곱보다 작으면 1을, 크면 0을 반환한다.
import math


def solution(num_list):
    prod_num = math.prod(num_list)
    sum_num = sum(num_list) ** 2

    return 1 if prod_num < sum_num else 0
