"""
문제: 9로 나눈 나머지
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181914
유형: 문자열
소요 시간: 4분
결과: 성공
접근 방법: 문자로 된 숫자를 정수에 넣고 9로 나눈 나머지를 반환한다.
시간복잡도: O(N^2)
"""


def solution(number):
    int_number = 0

    for ch in number:
        int_number = int_number * 10 + int(ch)

    return int_number % 9
