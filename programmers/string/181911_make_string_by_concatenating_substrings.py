"""
문제: 부분 문자열 이어 붙여 문자열 만들기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181911
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: zip 사용
시간복잡도: O(N * M)
"""


def solution(my_strings, parts):
    answer = []

    for string, (s, e) in zip(my_strings, parts):
        answer.append(string[s:e + 1])

    return "".join(answer)
