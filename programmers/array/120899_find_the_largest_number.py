"""
문제: 가장 큰 수 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120899
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: max()로 최댓값을 가지고 index()로 array에서 찾는다.
시간복잡도: O(N)
"""


def solution(array):
    max_number = max(array)

    return [max_number, array.index(max_number)]
