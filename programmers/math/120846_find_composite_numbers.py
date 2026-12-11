"""
문제: 합성수 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120846
유형: 수학
소요 시간: 10분
결과: 성공
접근 방법: 어떤 수의 제곱근까지 그 수를 나눴을 때 하나라도 나누어 떨어지면 합성수라는 개념을 사용한다.
시간복잡도: O(N sqrt N)
"""


# 1. 1 ~ 3은 합성수가 아니므로 만약 n이 3 이하이면 0을 반환한다.
# 2. 정답 정수를 0으로 초기화한다.
# 3. 4부터 n까지 i로 순회한다.
# 4. 약수는 i의 제곱근을 기준으로 개수를 파악할 수 있기 때문에 2부터 i의 제곱근을 순회한다.
# 5. 만약 순회하는 숫자로 i가 나누어 떨어지면 합성수가 되기 때문에 정답 정수를 1 증가시키고 다음 i로 넘어간다.
# 6. 정답 정수를 반환한다.
def solution(n):
    if n < 4:
        return 0

    answer = 0

    for i in range(4, n + 1):
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                answer += 1
                break

    return answer
