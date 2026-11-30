"""
문제: 홀짝에 따라 다른 값 반환하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181935
유형: 조건문
소요 시간: 3분
결과: 성공
접근 방법: sum()과 컴프리헨션으로 푼다.
시간복잡도: O(N)
"""


# 1. 홀수인 경우 1부터 n까지 2씩 증가시켜 더한다.
# 2. 짝우신 경우 2부터 n까지 2씩 증가시켜 제곱한 값을 더한다.
def solution(n):
    if n % 2 != 0:
        return sum(i for i in range(1, n + 1, 2))

    return sum(i ** 2 for i in range(2, n + 1, 2))
