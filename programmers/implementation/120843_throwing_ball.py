"""
문제: 공 던지기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120843
유형: 구현 ⋅ 시뮬레이션
소요 시간: 10분
결과: 성공
접근 방법: while문과 나머지 연산으로 반복 루프
시간복잡도: O(N)
"""


def solution(numbers, k):
    person = 0
    count = 0

    while count < k - 1:
        person = (person + 2) % len(numbers)
        count += 1

    return numbers[person]
