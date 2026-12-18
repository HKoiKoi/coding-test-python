"""
문제: 5명씩
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181886
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: 리스트 슬라이싱을 사용한다.
시간복잡도: O(N)
"""


def solution(names):
    return names[::5]
