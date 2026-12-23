"""
문제: 스택 수열
링크: https://acmicpc.net/problem/1874
유형: 스택/큐
소요 시간: 45분 초과 → 18분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 1부터 오름차순으로 숫자를 스택에 push하며, 목표 값과 스택 맨 위 원소가 같을 때 pop해 수열을 만든다.
시간복잡도: O(N)
"""

# 1. n을 입력받는다.
# 2. n번 반복하면서 한 줄에 숫자 하나씩 입력받아 스택 수열로 만든다.
# 3. 스택, 정답 배열, 현재 숫자, 현재 인덱스를 각각 1과 +, 2, 0으로 초기화한다.
# 4. 인덱스가 n보다 작을 때까지 반복한다.
# 5. 현재 스택 수열의 값을 변수로 추출한다.
# 6. target가 같아질 때까지 스택에 현재 숫자를 넣고 정답 배열에 +를 넣고 현재 숫자를 1 증가한다.
# 7. 만약 현재 스택 수열의 값이 현재 숫자와 같다면 스택에서 현재 숫자를 제거하고 정답 배열에 -를 추가한다.
# 8. 현재 인덱스를 1 증가시킨다.
# 9. 만약 스택에 숫자가 남아있다면 스택 수열을 만들 수 없으므로 NO를 출력한다.
# 10. 그렇지 않다면 정답 배열을 언패킹하여 한줄씩 출력한다.
import sys

input = sys.stdin.readline

n = int(input())
sequence = [int(input()) for _ in range(n)]

stack = [1]
answer = ["+"]
number = 2
index = 0

while index < n:
    target = sequence[index]

    while target >= number:
        stack.append(number)
        answer.append("+")
        number += 1

    if target == stack[-1]:
        stack.pop()
        answer.append("-")

    index += 1

if stack:
    print("NO")
else:
    print(*answer, sep="\n")
