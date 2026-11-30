"""
문제: 배열의 평균값
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120817
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: 평균값 구하는 방법을 그대로 쓰면 된다.
시간복잡도: O(N)
"""


# 1. numbers의 원소들을 전부 더한다.
# 2. numbers의 길이로 나눠 반환한다.
def solution(numbers):
    return sum(numbers) / len(numbers)
