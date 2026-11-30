"""
문제: 피자 나눠 먹기 (3)
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120816
유형: 수학
소요 시간: 3분
결과: 성공
접근 방법: slice 단위로 묶어 정수 나눗셈을 하기 위해 1을 빼고 마지막에 1을 더해 판수를 맞춰준다.
시간복잡도: O(1)
"""


# 1. 1 ~ slice 까지 한 판으로 묶기 때문에 1을 빼고 조각으로 정수 나눗셈을 한다.
# 2. 판 수이므로 1을 더해 최종 피자 판 수를 구한다.
def solution(slice, n):
    return (n - 1) // slice + 1
