"""
문제: 문자열이 몇 번 등장하는지 세기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181871
유형: 문자열
소요 시간: 8분
결과: 성공
접근 방법: 인덱스부터 pat의 길이만큼 잘라내서 pat과 같으면 문자열 등장 횟수를 1 증가해서 계산한다.
시간복잡도: O(N * M)
"""


def solution(myString, pat):
    count = 0
    index = 0

    while index <= len(myString) - len(pat):
        if myString[index:index + len(pat)] == pat:
            count += 1

        index += 1

    return count
