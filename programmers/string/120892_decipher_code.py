"""
문제: 암호 해독
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120892
유형: 문자열
소요 시간: 3분
결과: 성공
접근 방법: 슬라이싱을 활용한다.
시간복잡도: O(N)
"""


def solution(cipher, code):
    return "".join(cipher[code - 1::code])
