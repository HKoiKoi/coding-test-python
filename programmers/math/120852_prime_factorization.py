"""
문제: 소인수분해
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120852
유형: 수학
소요 시간: 15분 초과 → 15분(1일) → 10분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 2부터 n의 제곱근까지 순회하며 n이 나누어 떨어지면 해당 수를 소인수로 기록하고 더 이상 나누어 떨어지지 않을 때까지 계속 나눈다. 반복이 끝난 뒤 n이 1보다 크다면 남은 n도 소수이므로 결과에 추가한다.
시간복잡도: O(N sqrt N)
"""


# 1. 정답을 담을 배열을 빈 배열로 초기화한다.
# 2. 최소 약수를 2로 초기화한다.
# 3. 약수는 n의 제곱근보다 클 수 없기 때문에 약수의 제곱이 n보다 크지 않을 때까지 반복한다.
# 4. 만약 약수라고 하는 그 숫자가 n의 약수라면 정답 배열에 추가하고 n이 나누어 떨어질 때까지 n을 약수로 나눈다.
# 5. 약수를 1 증가한다.
# 6. while문을 빠져나와도 n이 1보다 크다면 n 자체로 소인수이므로 n을 정답 배열에 추가한다.
# 7. 정답 배열을 반환한다.
def solution(n):
    answer = []
    divisor = 2

    while divisor ** 2 <= n:
        if n % divisor == 0:
            answer.append(divisor)

            while n % divisor == 0:
                n //= divisor

        divisor += 1

    if n > 1:
        answer.append(n)

    return answer
