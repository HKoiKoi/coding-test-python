"""
문제: 카운트 업
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181920
유형: 반복문
소요 시간: 1분
결과: 성공
접근 방법: 리스트 컴프리헨션
시간복잡도: O(N)
"""


def solution(start_num, end_num):
    return [num for num in range(start_num, end_num + 1)]
