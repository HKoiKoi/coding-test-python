"""
문제: 문자열 정렬하기 (1)
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120850
유형: 정렬
소요 시간: 2분
결과: 성공
접근 방법: isdigit() 사용하여 숫자 문자인지 확인
시간복잡도: O(N log N)
"""


def solution(my_string):
    return sorted([int(ch) for ch in my_string if ch.isdigit()])
