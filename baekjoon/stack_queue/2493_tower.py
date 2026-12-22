"""
문제: 탑
링크: https://acmicpc.net/problem/2493
유형: 스택/큐
소요 시간: 45분 초과
결과: 풀이 참고
접근 방법: 왼쪽의 탑들을 스택에 유지하고 현재 탑보다 낮은 탑을 제거한다.
시간복잡도: O(N)
"""

# 1. 탑들의 수인 N을 입력받는다.
# 2. 탑들의 높이를 한 줄에 빈 칸을 두고 받는다.
# 3. 출력을 위한 정답 배열을 N의 길이만큼 0으로 초기화하고 인덱스를 담을 스택을 빈 배열로 초기화한다.
# 4. 0부터 탑들의 수만큼 순회한다.
# 5. 스택(왼쪽으로 보낼 탑)이 존재하고 해당 탑이 현재 탑보다 높이가 높아지거나 같아질 때까지 스택에서 탑을 제거한다.
# 6. 만약 스택(왼쪽으로 보낼 탑)이 존재한다면 해당 탑의 인덱스 + 1이 현재 탑에서 신호를 보낼 수 있는 탑이다.
# 7. 스택에 현재 탑의 인덱스를 추가한다.
# 8. 반복문을 빠져나오면 출력 형식에 맞춰 언패킹으로 출력한다.
import sys

input = sys.stdin.readline

N = int(input())
heights = list(map(int, input().split()))

answer = [0] * N
tops = []

for i in range(N):
    while tops and heights[tops[-1]] < heights[i]:
        tops.pop()

    if tops:
        answer[i] = tops[-1] + 1

    tops.append(i)

print(*answer)
