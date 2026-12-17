"""
문제: 순서 바꾸기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181891
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: n부터 시작하는 배열과 n 직전까지의 배열을 더했다.
시간복잡도: O(N)
"""


def solution(num_list, n):
    return num_list[n:] + num_list[:n]
