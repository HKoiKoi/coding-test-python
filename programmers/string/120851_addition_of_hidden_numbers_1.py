"""
문제: 숨어있는 숫자의 덧셈 (1)
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120851
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: isdigit() 사용하여 숫자 문자인지 확인
시간복잡도: O(N)
"""


def solution(my_string):
    return sum(int(ch) for ch in my_string if ch.isdigit())
