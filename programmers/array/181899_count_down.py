"""
문제: 카운트 다운
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181899
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: start_num에서 end_num까지 1씩 빼며 배열 만들고 반환한다.
시간복잡도: O(N)
"""


def solution(start_num, end_num):
    return list(range(start_num, end_num - 1, -1))
