"""
문제: 스택 수열
링크: https://acmicpc.net/problem/1874
유형: 스택/큐
소요 시간: 45분 초과
결과: 풀이 참고
접근 방법: 1부터 오름차순으로 숫자를 스택에 push하며, 목표 값과 스택 맨 위 원소가 같을 때 pop해 수열을 만든다.
시간복잡도: O(N)
"""

# 1. n을 입력받는다.
# 2. 정수를 입력받아 수열로 만든다.
# 3. 스택을 1로 초기화하고 출력을 위한 +, -를 담을 정답 배열을 +로 초기화하고 현재 숫자를 2로 초기화한다.
# 4. 0부터 수열의 길이만큼 순회한다.
# 5. 현재 목표 숫자를 변수에 저장한다.
# 6. 만약 스택이 존재하지 않는다면 스택에 현재 숫자를 넣고 현재 숫자를 1 증가하고 정답 배열에 +를 추가한다.
# 7. 스택이 비어있지 않고, 목표 숫자가 스택의 마지막 원소보다 클 동안 반복한다.
# 8. 스택에 현재 숫자를 넣고 현재 숫자를 1 증가하고 정답 배열에 +를 추가한다.
# 9. 만약 스택의 마지막 원소와 수열의 원소가 같다면 스택에서 팝하고 정답 배열에 -를 추가한다.
# 10. 순회를 마친 후 스택이 남아있다면 스택 수열을 만들 수 없으므로 "NO"를 출력한다.
# 11. 그렇지 않다면 정답 배열을 언패킹하여 줄바꿈을 구분자로 출력한다.
import sys

input = sys.stdin.readline

n = int(input())
sequence = [int(input()) for _ in range(n)]

stack = [1]
answer = ["+"]
number = 2

for i in range(len(sequence)):
    target = sequence[i]

    if not stack:
        stack.append(number)
        number += 1
        answer.append("+")

    while stack and target > stack[-1]:
        stack.append(number)
        number += 1
        answer.append("+")

    if target == stack[-1]:
        stack.pop()
        answer.append("-")

if stack:
    print("NO")
else:
    print(*answer, sep="\n")
