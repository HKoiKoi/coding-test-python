"""
문제: 소인수분해
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120852
유형: 수학
소요 시간: 15분 초과
결과: 풀이 참고
접근 방법: 2부터 n의 제곱근까지 순회하며 n이 나누어 떨어지면 해당 수를 소인수로 기록하고 더 이상 나누어 떨어지지 않을 때까지 계속 나눈다. 반복이 끝난 뒤 n이 1보다 크다면 남은 n도 소수이므로 결과에 추가한다.
시간복잡도: O(N sqrt N)
"""


def solution(n):
    answer = []
    d = 2

    while d * d <= n:
        if n % d == 0:
            answer.append(d)

            while n % d == 0:
                n //= d
        d += 1

    if n > 1:
        answer.append(n)

    return answer


print(solution(12))
print(solution(17))
print(solution(420))
