"""
문제: 회문
링크: https://acmicpc.net/problem/17609
유형: 문자열
소요 시간: 45분 초과 → 19분(1일) → 17분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 양 끝에서 포인터를 좁히며 비교. 처음 불일치하면 왼쪽 또는 오른쪽 문자 하나를 뺀 남은 구간이 회문인지 확인해 유사 회문(1)과 일반 문자열(2)을 구분. 끝까지 일치하면 회문(0)
시간복잡도: O(N)
"""

# 1. T를 입력받는다.
# 2. T만큼 문자열을 입력받는다.
# 3. 회문 검사를 위한 시작 인덱스와 끝 인덱스를 추출한다.
# 4. 시작 인덱스가 끝 인덱스보다 작을 때까지만 반복한다.
# 5. 만약 시작 인덱스와 끝 인덱스의 각 문자가 같지 않다면 회문이 아니므로 유사회문 검사를 해야 한다.
# 6. 시작 인덱스 + 1부터 끝 인덱스까지 자른 문자열과 시작 인덱스부터 끝 인덱스 - 1까지 자른 문자열을 만든다.
# 7. 만약 두 문자열 중 하나라도 각 문자열을 뒤집은 문자열과 같다면 유사회문으로 1을 반환한다.
# 8. 같지 않다면 2를 반환한다.
# 9. 시작 인덱스를 1 증가하고 끝 인덱스를 1 감소해서 안쪽 문자를 이어서 검사한다.
# 10. 반복문을 빠져나오면 회문이기 때문에 0을 반환한다.
import sys

input = sys.stdin.readline


def is_palindrome(string):
    start = 0
    end = len(string) - 1

    while start < end:
        if string[start] != string[end]:
            start_plus_one_string = string[start + 1:end + 1]
            end_minus_one_string = string[start:end]

            if start_plus_one_string == start_plus_one_string[::-1] or end_minus_one_string == end_minus_one_string[
                ::-1]:
                return 1
            else:
                return 2

        start += 1
        end -= 1

    return 0


T = int(input())

for _ in range(T):
    print(is_palindrome(input().rstrip()))
