"""
문제: 짝수는 싫어요
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120813
유형: 수학
소요 시간: 3분
결과: 성공
접근 방법: 1부터 시작해서 2씩 더해 홀수를 만들고 n까지 담는다.
시간복잡도: O(N)
"""


# 1. 1부터 n까지 2씩 더해가며 배열에 담고 반환한다.
def solution(n):
    return [i for i in range(1, n + 1, 2)]
