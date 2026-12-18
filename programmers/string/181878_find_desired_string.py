"""
문제: 원하는 문자열 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181878
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: upper()를 사용한다.
시간복잡도: O(N + M)
"""


def solution(myString, pat):
    return 1 if pat.upper() in myString.upper() else 0
