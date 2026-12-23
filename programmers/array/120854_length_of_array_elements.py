"""
문제: 배열 원소의 길이
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120854
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: 리스트컴프리헨션으로 문자열의 길이를 배열로 만들어 반환한다.
시간복잡도: O(N)
"""


def solution(strlist):
    return [len(string) for string in strlist]
