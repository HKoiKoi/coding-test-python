"""
문제: 회문
링크: https://acmicpc.net/problem/17609
유형: 문자열
소요 시간: 45분 초과 → 19분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 양 끝에서 포인터를 좁히며 비교. 처음 불일치하면 왼쪽 또는 오른쪽 문자 하나를 뺀 남은 구간이 회문인지 확인해 유사 회문(1)과 일반 문자열(2)을 구분. 끝까지 일치하면 회문(0)
시간복잡도: O(N)
"""

# 1. T를 입력받는다.
# 2. T의 개수만큼 문자열을 입력받는다.
# 3. 회문 검사 함수를 만들어 T의 개수만큼 문자열을 넣어 출력한다.
# 4. 시작 인덱스와 맨 뒤 인덱스를 각각 0, 문자열의 길이 - 1 로 초기화한다.
# 5. left가 right보다 작을 때까지 반복한다.
# 6. 만약 문자열에서 left와 right번째 문자가 같지 않으면 회문이 아니므로 유사회문 검사를 해야 한다.
# 7. 문자를 앞 하나 자른 것과 뒤 하나 자른 것을 뒤집어서 각각 비교해서 하나라도 뒤집은 것과 같다면 유사 회문이다.
# 8. 그렇지 않다면 일반 문자열이다.
import sys

input = sys.stdin.readline


def palindrome(string):
    left = 0
    right = len(string) - 1

    while left < right:
        if string[left] != string[right]:
            left_plus_one_string = string[left + 1:right + 1]
            right_minus_one_string = string[left:right]

            if left_plus_one_string == left_plus_one_string[::-1] or right_minus_one_string == right_minus_one_string[
                ::-1]:
                return 1
            else:
                return 2

        left += 1
        right -= 1

    return 0


T = int(input())

for _ in range(T):
    print(palindrome(input().rstrip()))
