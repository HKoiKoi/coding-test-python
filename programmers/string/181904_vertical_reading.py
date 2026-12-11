"""
문제: 세로 읽기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181904
유형: 문자열
소요 시간: 5분
결과: 성공
접근 방법: m을 기준으로 c번째 문자를 뽑아낸다.
시간복잡도: O(N)
"""


def solution(my_string, m, c):
    answer = [my_string[i] for i in range(len(my_string)) if i % m == c - 1]

    return "".join(answer)
