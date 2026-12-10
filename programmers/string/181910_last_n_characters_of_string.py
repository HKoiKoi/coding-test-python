"""
문제: 문자열의 뒤의 n글자
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181910
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: 음수 인덱스부터 슬라이싱하여 풀이
시간복잡도: O(N)
"""


def solution(my_string, n):
    return my_string[-n:]
