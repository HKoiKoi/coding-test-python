"""
문제: 접미사인지 확인하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181908
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: 접미사는 무조건 뒤에서부터 시작하므로 접미사의 길이에 음수로 슬라이싱하여 접미사와 같은 비교하였다.
시간복잡도: O(N)
"""


def solution(my_string, is_suffix):
    return 1 if my_string[-len(is_suffix):] == is_suffix else 0
