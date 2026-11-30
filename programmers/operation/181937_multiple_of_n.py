"""
문제: n의 배수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181937
유형: 연산
소요 시간: 1분
결과: 성공
접근 방법: 삼항 연산자로 분기한다.
시간복잡도: O(1)
"""


# 1. num이 n의 배수인지 확인한다.
# 2. 배수이면 1을, 그렇지 않으면 0을 반환한다.
def solution(num, n):
    return 1 if num % n == 0 else 0
