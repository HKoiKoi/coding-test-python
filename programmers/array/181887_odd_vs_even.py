"""
문제: 홀수 vs 짝수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181887
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: sum()과 max()를 사용한다.
시간복잡도: O(N)
"""


def solution(num_list):
    return max(sum(num_list[1::2]), sum(num_list[::2]))
