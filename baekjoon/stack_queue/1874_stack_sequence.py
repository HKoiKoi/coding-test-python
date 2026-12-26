"""
문제: 스택 수열
링크: https://acmicpc.net/problem/1874
유형: 스택/큐
소요 시간: 45분 초과 → 18분(1일) → 26분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 1부터 오름차순으로 숫자를 스택에 push하며, 목표 값과 스택 맨 위 원소가 같을 때 pop해 수열을 만든다.
시간복잡도: O(N)
"""

# 1. n을 입력받는다.
# 2. n개의 출에 숫자를 입력받아 스택 수열로 저장한다.
# 3. 스택을 1이 들어있는 배열로, 숫자를 2로, 정답 배열을 "+"이 담긴 배열로, 스택 수열의 인덱스를 0으로 초기화한다.
# 4. 스택 수열의 인덱스가 n보다 작을 때까지 반복한다.
# 5. 스택 수열의 첫 번째 원소를 타겟 변수로 만든다.
# 6. 스택이 존재하지 않거나 스택이 존재하고 스택의 마지막 값이 타겟보다 작지 않을 때까지 스택에 현재 숫자를 추가하고 정답 배열에 "+"를 추가하고 숫자를 1 증가한다.
# 7. 만약 스택의 마지막 값과 타겟이 동일하다면 정답 배열에 "-"를 추가하고 스택에서 마지막 값을 뺀다.
# 8. 인덱스를 1 증가한다.
# 9. 만약 반복문을 빠져나와 스택이 남아있다면 "NO"를 출력한다.
# 10. 그렇지 않다면 정답 배열을 줄바꿈하여 한 줄에 하나씩 출력한다.
import sys

input = sys.stdin.readline

n = int(input())
sequence = [int(input()) for _ in range(n)]
stack = [1]
number = 2
answer = ["+"]
index = 0

while index < n:
    target = sequence[index]

    while not stack or (stack and stack[-1] < target):
        answer.append("+")
        stack.append(number)
        number += 1

    if stack[-1] == target:
        answer.append("-")
        stack.pop()

    index += 1

if stack:
    print("NO")
else:
    print(*answer, sep="\n")
