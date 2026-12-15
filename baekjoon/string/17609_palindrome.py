"""
문제: 회문
링크: https://acmicpc.net/problem/17609
유형: 문자열
소요 시간: 45분 초과 → 19분(1일) → 17분(3일) → 18분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 양 끝에서 포인터를 좁히며 비교. 처음 불일치하면 왼쪽 또는 오른쪽 문자 하나를 뺀 남은 구간이 회문인지 확인해 유사 회문(1)과 일반 문자열(2)을 구분. 끝까지 일치하면 회문(0)
시간복잡도: O(N)
"""

# 1. T를 입력받는다.
# 2. T번 만큼 반복하면서 문자열을 입력받아 회문인지 유사회문인지 일반 문자열인지 검사한다.
# 3. 시작 문자의 인덱스와 끝 문자의 인덱스를 변수에 담는다.
# 4. 시작 문자의 인덱스가 끝 문자의 인덱스보다 크지 않을 동안 반복한다.
# 5. 만약 시작 문자와 끝 문자가 같지 않으면 회문이 아니기 때문에 유사 회문인지 일반 문자열인지 확인한다.
# 6. 왼쪽 문자를 삭제한 문자열과 오른쪽 문자를 삭제한 문자열을 변수에 저장한다.
# 7. 만약 왼쪽 문자를 삭제한 문자열을 뒤집은 것과 동일하거나 오른쪽 문자를 삭제한 문자열을 뒤집은 것과 동일하다면 유사 회문이므로 1을 반환한다.
# 8. 두 경우 모두 동일하지 않으면 2를 반환한다.
# 9. 시작 문자의 인덱스에 1 더하고 끝 문자의 인덱스에 1을 빼서 안쪽 문자를 검사한다.
# 10. 반복문을 빠져나오면 회문이므로 0을 반환한다.
import sys

input = sys.stdin.readline


def is_palindrome(string):
    left = 0
    right = len(string) - 1

    while left < right:
        if string[left] != string[right]:
            left_deleted_string = string[left + 1:right + 1]
            right_deleted_string = string[left:right]

            if left_deleted_string == left_deleted_string[::-1] or right_deleted_string == right_deleted_string[::-1]:
                return 1
            else:
                return 2

        left += 1
        right -= 1

    return 0


T = int(input())

for _ in range(T):
    print(is_palindrome(input().rstrip()))
