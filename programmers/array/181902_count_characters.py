"""
문제: 문자 개수 세기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181902
유형: 배열
소요 시간: 5분
결과: 성공
접근 방법: islower()와 아스키 코드로 접근한다.
시간복잡도: O(N)
"""


def solution(my_string):
    answer = [0] * 52

    for ch in my_string:
        if ch.islower():
            answer[ord(ch) - ord("a") + 26] += 1
        else:
            answer[ord(ch) - ord("A")] += 1

    return answer
