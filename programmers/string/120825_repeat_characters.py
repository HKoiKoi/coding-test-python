"""
문제: 문자 반복 출력하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120825
유형: 문자열
소요 시간: 1분
결과: 성공
접근 방법: 문자와 정수 곱셈을 사용한다.
시간복잡도: O(N)
"""


def solution(my_string, n):
    answer = []

    for ch in my_string:
        answer.append(ch * n)

    return "".join(answer)
