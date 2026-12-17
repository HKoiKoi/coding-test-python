"""
문제: n개 간격의 원소들
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181888
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: n 간격으로 잘라 반환한다.
시간복잡도: O(N)
"""


def solution(num_list, n):
    return num_list[::n]
