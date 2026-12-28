"""
문제: 특정한 문자를 대문자로 바꾸기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181873
유형: 문자열
소요 시간: 3분
결과: 성공
접근 방법: alp인 문자만 upper()를 사용해 대문자로 변경한다.
시간복잡도: O(N)
"""


def solution(my_string, alp):
    return my_string.replace(alp, alp.upper())
