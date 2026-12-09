"""
문제: 배열 자르기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120833
유형: 배열
소요 시간: 1분
결과: 성공
접근 방법: 인덱스 슬라이싱 사용
시간복잡도: O(N)
"""


def solution(numbers, num1, num2):
    return numbers[num1:num2 + 1]
