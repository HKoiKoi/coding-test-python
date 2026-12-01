"""
문제: 소수 구하기
링크: https://acmicpc.net/problem/1929
유형: 수학
소요 시간: 30분 초과 → 19분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 에라토스테네스의 체를 통해 소수 구하기
시간복잡도: O(N log(log N))
"""

# 1. M, N 입력받기
# 2. 소수 판별 배열을 N + 1길이로 True로 초기화하기
# 3. 0, 1은 소수가 아니므로 False로 초기화하기
# 4. 2부터 N의 제곱근까지 순회하기
# 5. 소수인 경우 그 숫자의 제곱부터 i씩 증가하며 배수 지우기
# 6. M 이상 N 이하 범위에서 True인 인덱스만 출력하기
import sys

input = sys.stdin.readline

M, N = map(int, input().split())

is_prime = [True] * (N + 1)
is_prime[0] = is_prime[1] = False

for i in range(2, int(N ** 0.5) + 1):
    if is_prime[i]:
        for j in range(i ** 2, N + 1, i):
            is_prime[j] = False

print("\n".join(str(i) for i in range(M, N + 1) if is_prime[i]))
