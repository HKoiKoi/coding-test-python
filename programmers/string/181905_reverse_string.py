"""
문제: 문자열 뒤집기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181905
유형: 문자열
소요 시간: 1분
결과: 성공
접근 방법: 문자열을 s, e 기준으로 자르고 뒤집고 문자열들을 붙인다.
시간복잡도: O(N)
"""


def solution(my_string, s, e):
    return my_string[:s] + my_string[s:e + 1][::-1] + my_string[e + 1:]
