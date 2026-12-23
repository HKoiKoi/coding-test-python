"""
문제: 탑
링크: https://acmicpc.net/problem/2493
유형: 스택/큐
소요 시간: 45분 초과 → 18분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 왼쪽의 탑들을 스택에 유지하고 현재 탑보다 낮은 탑을 제거한다.
시간복잡도: O(N)
"""

# 1. N을 입력받는다.
# 2. N개의 탑을 입력받아 배열로 만든다.
# 3. 출력할 N 크기의 신호 배열을 0으로 초기화한다.
# 4. 탑들의 인덱스를 저장할 스택을 빈 배열로 초기화한다.
# 5. 0부터 N 크기만큼 반복한다.
# 6. 탑의 인덱스 스택이 존재하고 마지막 탑 인덱스의 높이가 현재 탑의 높이보다 작다면 탑 인덱스에서 마지막 탑 인덱스를 반복해서 제거한다.
# 7. 만약 탑 인덱스 스택이 존재하다면 수신이 가능한 탑이 존재하므로 현재 탑의 신호 수신하는 탑의 번호를 넣는다.
# 8. 탑 인덱스 스택에 현재 탑의 인덱스를 추가한다.
# 9. 출력 양식에 맞춰 언패킹하여 신호 배열을 출력한다.
import sys

input = sys.stdin.readline

N = int(input())
tops = list(map(int, input().split()))
signals = [0] * N
top_indexes = []

for i in range(N):
    while top_indexes and tops[top_indexes[-1]] < tops[i]:
        top_indexes.pop()

    if top_indexes:
        signals[i] = top_indexes[-1] + 1

    top_indexes.append(i)

print(*signals)
