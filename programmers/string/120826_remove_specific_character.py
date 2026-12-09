"""
문제: 특수 문자 제거하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120826
유형: 문자열
소요 시간: 4분
결과: 성공
접근 방법: replace 사용
시간복잡도: O(N)
"""


# 1. my_string의 letter를 빈 문자로 변경하여 반환한다.
def solution(my_string, letter):
    return my_string.replace(letter, "")
