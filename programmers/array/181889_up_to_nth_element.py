"""
문제: n 번째 원소까지
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181889
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: n까지 문자열을 잘라 반환한다.
시간복잡도: O(N)
"""


def solution(num_list, n):
    return num_list[:n]
