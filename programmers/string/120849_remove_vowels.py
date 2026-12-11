"""
문제: 모음 제거
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120849
유형: 문자열
소요 시간: 3분
결과: 성공
접근 방법: 모음인지 확인한다.
시간복잡도: O(N)
"""


def solution(my_string):
    vowels = {"a", "e", "i", "o", "u"}

    answer = [ch for ch in my_string if ch not in vowels]

    return "".join(answer)
