"""
문제: 영어가 싫어요
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120894
유형: 문자열
소요 시간: 15분 초과
결과: 풀이 참고
접근 방법: 영어에 해당하는 숫자를 인덱스로 변환한다.
시간복잡도: O(N)
"""


def solution(numbers):
    number_word = [
        "zero", "one", "two", "three", "four",
        "five", "six", "seven", "eight", "nine"
    ]

    for i, word in enumerate(number_word):
        numbers = numbers.replace(word, str(i))

    return int(numbers)
