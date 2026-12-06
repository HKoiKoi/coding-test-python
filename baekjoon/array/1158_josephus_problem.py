"""
문제: 요세푸스 문제
링크: https://acmicpc.net/problem/1158
유형: 배열
소요 시간: 30분 초과 → 18분(1일) → 15분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 배열과 나머지 연산으로 다음 인덱스를 계산해 제거 (TODO: deque로 개선)
시간복잡도: O(N^2)
"""

# 1. N과 K를 입력받는다.
# 2. 사람 배열을 1부터 N까지로 초기화한다.
# 3. 요세푸스 순열을 빈 배열로 초기화한다.
# 4. idx를 K - 1로 초기화한다.
# 5. 사람 배열이 빌 때까지 반복한다.
# 6. idx를 뽑아서 요세푸스 순열 배열에 추가한다.
# 7. 사람 배열의 길이가 0보다 클 때까지만 idx를 (idx + K - 1) % 사람 배열의 길이로 대입한다.
import sys

input = sys.stdin.readline

N, K = map(int, input().split())

people = list(range(1, N + 1))
josephus = []
idx = K - 1

while people:
    josephus.append(people.pop(idx))

    if len(people) > 0:
        idx = (idx + K - 1) % len(people)

print("<" + ", ".join(map(str, josephus)) + ">")
