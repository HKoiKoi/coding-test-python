"""
문제: 요세푸스 문제
링크: https://acmicpc.net/problem/1158
유형: 배열
소요 시간: 30분 초과 → 18분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 배열과 나머지 연산으로 다음 인덱스를 계산해 제거 (TODO: deque로 개선)
시간복잡도: O(N^2)
"""

# 1. N과 K를 입력받는다.
# 2. 정답 배열은 빈 배열로, 사람 배열은 1부터 N까지로, 시작 인덱스는 0으로 초기화한다.
# 3. 사람 배열의 길이가 0이 될 때까지 요세푸스 순열을 만드는 로직을 반복한다.
# 4. K번째 사람은 0 ~ N - 1까지이므로 시작 인덱스 + K - 1을 사람 배열의 길이로 나눈 나머지다.
# 5. 정답 배열에 해당 인덱스에 위치한 사람의 번호를 넣는다.
# 6. 문제의 출력 형식에 맞춰 출력한다.
import sys

input = sys.stdin.readline

N, K = map(int, input().split())

answer = []
people = list(range(1, N + 1))
index = 0

while people:
    index = (index + K - 1) % len(people)
    answer.append(people.pop(index))

print("<" + ", ".join(map(str, answer)) + ">")
