"""
문제: 스택 수열
링크: https://acmicpc.net/problem/1874
유형: 스택/큐
소요 시간: 45분 초과 → 18분(1일) → 26분(3일) → 14분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 1부터 오름차순으로 숫자를 스택에 push하며, 목표 값과 스택 맨 위 원소가 같을 때 pop해 수열을 만든다.
시간복잡도: O(N)
"""

# 1. n을 입력받는다.
# 2. n개의 줄에 정수를 입력받아 스택 수열로 만든다.
# 3. 정답 배열을 "+"로 초기화한다.
# 4. 스택을 1로 초기화한다.
# 5. 현재 숫자를 2로 초기화한다.
# 6. n의 크기만큼 반복한다.
# 7. 스택 수열의 현재 수를 변수로 저장한다.
# 8. 스택이 비어있지 않고 스택의 마지막 원소가 스택 수열의 현재 수보다 같아질 때까지 스택에 숫자를 추가하고 숫자를 증가하고 정답 배열에 "+"를 추가한다.
# 9. 만약 스택의 마지막 원소가 스택 수열의 현재 수랑 같다면 스택에서 마지막 원소를 빼고 정답 배열에 "-"를 추가한다.
# 10. 만약 스택이 남아있다면 "NO"를 그렇지 않다면 정답 배열을 언패킹하여 줄바꿈으로 출력한다.
import sys

input = sys.stdin.readline

n = int(input())
sequence = [int(input()) for _ in range(n)]

answer = ["+"]
stack = [1]
number = 2

for i in range(n):
    target = sequence[i]

    while not stack or (stack and stack[-1] < target):
        stack.append(number)
        number += 1
        answer.append("+")

    if stack[-1] == target:
        stack.pop()
        answer.append("-")

if stack:
    print("NO")
else:
    print(*answer, sep="\n")
