"""
문제: 순서쌍의 개수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120836
유형: 수학
소요 시간: 4분
결과: 성공
접근 방법: 순서쌍이 제곱근을 중심으로 반복이기 때문에 제곱근까지만 작업한다.
시간복잡도: O(sqrt N)
"""


# 1. 정답 정수를 0으로 초기화한다.
# 2. n의 제곱근까지 반복한다.
# 3. 해당 수로 n이 나누어 떨어지는지 확인한다.
# 4. 만약 해당 수로 나누어 떨어진다면 그 수의 제곱이 n이 되는지 체크하고 제곱이 n이 되면 정답 정수에 1을 더한다.
# 5. 제곱이 n이 되지 않으면 정답 정수에 2를 더한다.
# 6. 정답 정수를 반환한다.
def solution(n):
    answer = 0

    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i ** 2 == n:
                answer += 1
            else:
                answer += 2

    return answer
