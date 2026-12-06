"""
문제: 옷가게 할인 받기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120818
유형: 수학
소요 시간: 4분
결과: 성공
접근 방법: 분기 처리
시간복잡도: O(1)
"""


def solution(price):
    if price >= 500000:
        return int(price * 0.8)
    elif price >= 300000:
        return int(price * 0.9)
    elif price >= 100000:
        return int(price * 0.95)
    else:
        return price
