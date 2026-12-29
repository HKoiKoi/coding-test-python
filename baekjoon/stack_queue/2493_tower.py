"""
문제: 탑
링크: https://acmicpc.net/problem/2493
유형: 스택/큐
소요 시간: 45분 초과 → 18분(1일) → 18분(3일) → 21분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 왼쪽의 탑들을 스택에 유지하고 현재 탑보다 낮은 탑을 제거한다.
시간복잡도: O(N)
"""

# 1. N을 입력받는다.
# 2. N개의 탑들의 높이를 입력받아 배열로 만든다.
# 3. 레이저 신호를 수신한 탑들의 번호를 담을 배열을 N의 크기만큼 0으로 초기화한다.
# 4. 이전 탑의 인덱스를 저장할 스택을 빈 배열로 초기화한다.
# 5. N만큼 반복한다.
# 6. 스택이 비어있지 않고 스택의 마지막 탑의 높이가 현재 탑의 높이보다 작다면 스택을 제거하는 과정을 반복한다.
# 7. 만약 스택이 비어있지 않다면 현재 탑의 신호를 보낼 수 있는 탑이 있으므로 스택의 마지막 탑의 인덱스 + 1을 신호 배열의 원소값으로 넣는다.
# 8. 현재 탑의 인덱스를 스택에 추가한다.
# 9. 신호를 담은 배열을 언패킹하여 출력한다.
import sys

input = sys.stdin.readline

N = int(input())
tower_heights = list(map(int, input().split()))

signal = [0] * N
towers = []

for i in range(N):

    while towers and tower_heights[towers[-1]] < tower_heights[i]:
        towers.pop()

    if towers:
        signal[i] = towers[-1] + 1

    towers.append(i)

print(*signal)
