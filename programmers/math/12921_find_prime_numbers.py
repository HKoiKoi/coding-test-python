"""
문제: 소수 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/12921
유형: 수학
소요 시간: 6분
결과: 성공
접근 방법: 에라토스테네스의 체를 통해 소수 구하기
시간복잡도: O(N log(log N))
"""


# 1. 소수 판별 배열을 True로 0 ~ n 크기로 만든다.
# 2. 0, 1은 소수가 아니므로 False로 바꾼다.
# 3. 2부터 n의 제곱근까지 순회한다.
# 4. 만약 그 숫자가 소수이면 그 숫자의 제곱의 배수는 소수가 아니므로 False로 변경한다.
# 5. 소수 판별 배열이 True인 것들만 더해 반환한다.
def solution(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i ** 2, n + 1, i):
                is_prime[j] = False

    return sum(is_prime)
