"""
문제: 뒤집기
링크: https://acmicpc.net/problem/1439
유형: 문자열
소요 시간: 12분
결과: 성공
접근 방법: 뒤집는 횟수를 현재 값과 다음 값을 비교해서 구한다.
시간복잡도: O(N) (S의 길이)
"""

# 1. S 입력받기
# 2. 0으로 만드는 횟수와 1로 만드는 횟수를 담을 변수를 0으로 초기화한다.
# 3. 처음 인덱스의 값이 1이면 0으로 만드는 횟수 증가, 0이면 1로 만드는 횟수 증가
# 4. 0번째 인덱스부터 S의 길이 - 2번째 인덱스까지 순회한다.
# 5. 현재 값과 다음 값이 동일하지 않으면 뒤집어야 한다.
# 6. 만약 다음 값이 1이면 0으로 만드는 횟수 증가, 0이면 1로 만드는 횟수 증가
# 7. 0으로 만드는 횟수와 1로 만드는 횟수 중 작은 값을 출력한다.
import sys

input = sys.stdin.readline

S = input().rstrip()

count_to_zero = 0
count_to_one = 0

if S[0] == "1":
    count_to_zero += 1
else:
    count_to_one += 1

for i in range(len(S) - 1):
    if S[i] != S[i + 1]:
        if S[i + 1] == "1":
            count_to_zero += 1
        else:
            count_to_one += 1

print(min(count_to_zero, count_to_one))
