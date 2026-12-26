"""
문제: 탑
링크: https://acmicpc.net/problem/2493
유형: 스택/큐
소요 시간: 45분 초과 → 18분(1일) → 18분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 왼쪽의 탑들을 스택에 유지하고 현재 탑보다 낮은 탑을 제거한다.
시간복잡도: O(N)
"""

# 1. N을 입력받는다.
# 2. N개의 탑들을 입력받아 배열로 만든다.
# 3. 탑들의 신호를 담을 배열을 N 크기의 0으로 초기화한다.
# 4. 탑들의 인덱스를 담을 스택을 빈 배열로 초기화한다.
# 5. N만큼 반복한다.
# 6. 탑 인덱스 스택이 존재하고 해당 탑의 크기보다 현재 탑의 크기가 크다면 탑 인덱스 스택에서 해당 탑을 반복해서 지운다.
# 7. 그리고 탑의 인덱스 스택이 존재하다면 레이저 신호를 수신할 수 있으므로 해당 탑의 인덱스 + 1을 신호를 담을 배열의 현재 탑에 대입한다.
# 8. 현재 탑의 인덱스를 탑 인덱스 스택에 추가한다.
# 9. 신호를 담을 배열을 언패킹하여 출력한다.
import sys

input = sys.stdin.readline

N = int(input())

towers = list(map(int, input().split()))
signals = [0] * N
tower_indexes = []

for i in range(N):
    while tower_indexes and towers[tower_indexes[-1]] < towers[i]:
        tower_indexes.pop()

    if tower_indexes:
        signals[i] = tower_indexes[-1] + 1

    tower_indexes.append(i)

print(*signals)
