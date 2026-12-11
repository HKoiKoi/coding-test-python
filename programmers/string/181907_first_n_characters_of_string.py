"""
문제: 문자열의 앞의 n글자
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181907
유형: 문자열
소요 시간: 1분
결과: 성공
접근 방법: 0번째 인덱스부터 n 만큼 잘라 반환한다.
시간복잡도: O(N)
"""


def solution(my_string, n):
    return my_string[:n]
