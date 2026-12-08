"""
문제: 회문
링크: https://acmicpc.net/problem/17609
유형: 문자열
소요 시간: 45분 초과
결과: 풀이 참고
접근 방법: 양 끝에서 포인터를 좁히며 비교. 처음 불일치하면 왼쪽 또는 오른쪽 문자 하나를 뺀 남은 구간이 회문인지 확인해 유사 회문(1)과 일반 문자열(2)을 구분. 끝까지 일치하면 회문(0)
시간복잡도: O(N) (N = string의 길이)
"""

import sys

input = sys.stdin.readline


def is_palindrome(string):
    left = 0
    right = len(string) - 1

    while left < right:
        if string[left] == string[right]:
            left += 1
            right -= 1
        else:
            del_left = string[left + 1:right + 1]
            del_right = string[left:right]

            if del_left == del_left[::-1] or del_right == del_right[::-1]:
                return 1
            else:
                return 2

    return 0


T = int(input())

for _ in range(T):
    print(is_palindrome(input().rstrip()))
