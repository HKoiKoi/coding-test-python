"""
문제: 팩토리얼
링크: https://acmicpc.net/problem/10872
유형: 수학
소요 시간: 4분
결과: 성공
접근 방법: 재귀 함수 사용
시간복잡도: O(N)
"""

# 1. N을 입력받는다.
# 2. 재귀 함수로 자기 자신을 N - 1을 호출하고 N을 곱한다.
# 3. 탈출 조건은 N이 1보다 이하일 때다.
# 4. 탈출할 때 1을 반환한다.
import sys

input = sys.stdin.readline


def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)


N = int(input())

print(factorial(N))
