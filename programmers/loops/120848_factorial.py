"""
문제: 팩토리얼
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120848
유형: 반복문
소요 시간: 6분
결과: 성공
접근 방법: 1!에 2부터 숫자를 곱해가면서 n보다 커지게 되면 해당 곱한 숫자에서 2를 빼고 반환한다.
시간복잡도: O(log N / log(logN))
"""


def solution(n):
    f = 1
    idx = 2

    while f <= n:
        f *= idx
        idx += 1

    return idx - 2
