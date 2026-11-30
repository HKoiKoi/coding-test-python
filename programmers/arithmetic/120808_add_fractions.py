"""
문제: 분수의 덧셈
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120808
유형: 사칙연산
소요 시간: 3분
결과: 성공
접근 방법: 두 분수를 통분해 분자/분모를 구한 뒤, 유클리드 호제법으로 GCD를 계산해 약분한다. (math.gcd를 쓰면 직접 계산하지 않아도 됨)
시간복잡도: O(log(min(분자, 분모)))
"""


def get_gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return a


def solution(numer1, denom1, numer2, denom2):
    common_denom = denom1 * denom2
    common_numer = numer1 * denom2 + numer2 * denom1

    gcd = get_gcd(common_numer, common_denom)

    return [common_numer // gcd, common_denom // gcd]
