"""
문제: 소수 구하기
링크: https://acmicpc.net/problem/1929
유형: 수학
소요 시간: 30분 초과 → 19분(1일) → 9분(3일) → 6분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 에라토스테네스의 체를 통해 소수 구하기
시간복잡도: O(N log(log N))
"""

# 1. M, N을 입력받는다.
# 2. 소수 판별 배열을 N + 1의 크기까지 True로 초기화한다.
# 3. 0, 1은 소수가 아니므로 False로 변경한다.
# 4. 2부터 N의 제곱근까지 순회한다.
# 5. 만약 해당 값이 소수이면 그 값의 제곱부터 그 값을 더해가며 N까지 순회한다.
# 6. 해당 값들은 소수가 아니기 때문에 False로 변경한다.
# 7. 소수 판별 배열의 M부터 N까지 값들을 순회하며 True이면 값을 출력한다.
import sys

input = sys.stdin.readline

M, N = map(int, input().split())

is_prime = [True] * (N + 1)

is_prime[0] = is_prime[1] = False

for i in range(2, int(N ** 0.5) + 1):
    if is_prime[i]:
        for j in range(i ** 2, N + 1, i):
            is_prime[j] = False

for i in range(M, N + 1):
    if is_prime[i]:
        print(i)
