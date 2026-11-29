"""
문제: 배열 두 배 만들기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120809
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: 리스트 컴프리헨션을 활용해 각 원소를 2배 곱해준다.
시간복잡도: O(N)
"""


def solution(numbers):
    return [num * 2 for num in numbers]
