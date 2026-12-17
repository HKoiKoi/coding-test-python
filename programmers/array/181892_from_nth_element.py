"""
문제: n 번째 원소부터
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181892
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: n - 1부터 끝까지 자르면 된다.
시간복잡도: O(N)
"""


def solution(num_list, n):
    return num_list[n - 1:]
