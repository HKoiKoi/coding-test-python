"""
문제: qr code
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181903
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: code를 r번째 문자부터 시작해서 q 간격으로 떨어진 문자를 모아 반환한다.
시간복잡도: O(N)
"""


def solution(q, r, code):
    return code[r::q]
