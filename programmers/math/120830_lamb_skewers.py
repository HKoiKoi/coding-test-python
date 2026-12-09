"""
문제: 양꼬치
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120830
유형: 수학
소요 시간: 4분
결과: 성공
접근 방법: 수학 계산으로 푼다.
시간복잡도: O(1)
"""


# 1. 12,000원을 n번 곱한 값과 k에서 n을 10으로 나눈 값을 빼고 2,000원을 곱한 값을 더해 반환한다.
def solution(n, k):
    return (12000 * n) + (2000 * (k - (n // 10)))
