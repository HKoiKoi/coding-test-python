"""
문제: 두 수의 나눗셈
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120806
유형: 사칙연산
소요 시간: 1분
결과: 성공
접근 방법: num1을 num2로 나눈 후 1,000을 곱해 int 형변환을 하여 반환한다.
시간복잡도: O(1)
"""


def solution(num1, num2):
    return int(num1 / num2 * 1000)
