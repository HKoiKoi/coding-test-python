"""
문제: 요세푸스 문제
링크: https://acmicpc.net/problem/1158
유형: 배열
소요 시간: 30분 초과
결과: 풀이 참고
접근 방법: 배열과 나머지 연산으로 다음 인덱스를 계산해 제거 (TODO: deque로 개선)
시간복잡도: O(N^2)
"""

# 1. N과 K를 입력받는다.
# 2. 처음 뽑아내야 하는 인덱스를 K - 1로, 정답 배열은 빈 배열로 초기화한다.
# 3. 사람들의 번호를 배열로 만든다.
# 4. 사람들 배열이 빌 때까지 요세푸스 문제 로직을 반복한다.
# 5. 뽑아내야 하는 인덱스의 번호를 뽑아 정답 배열에 넣는다.
# 6. 사람 배열의 크기가 0이 아닌 경우에만 다음 인덱스를 구한다.
# 7. 문제에서 요구하는 형식으로 출력한다.
import sys

input = sys.stdin.readline

N, K = map(int, input().split())

next_index = K - 1
answer = []

people_array = list(range(1, N + 1))

while people_array:
    answer.append(people_array.pop(next_index))

    if len(people_array) != 0:
        next_index = (next_index + (K - 1)) % len(people_array)

print("<" + ", ".join(map(str, answer)) + ">")
