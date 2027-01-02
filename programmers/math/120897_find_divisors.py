"""
문제: 약수 구하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120897
유형: 수학
소요 시간: 5분
결과: 성공
접근 방법: 1부터 n의 제곱근까지 반복하며 약수인지 확인한다.
시간복잡도: O(sqrt N)
"""


def solution(n):
    answer = []

    for i in range(1, int(n ** 0.5) + 1):
        if i * i == n:
            answer.append(i)
        elif n % i == 0:
            answer.append(i)
            answer.append(n // i)

    return sorted(answer)
