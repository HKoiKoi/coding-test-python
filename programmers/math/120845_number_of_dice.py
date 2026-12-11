"""
문제: 주사위의 개수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120845
유형: 수학
소요 시간: 8분
결과: 성공
접근 방법: box의 각 가로, 세로, 높이를 n으로 나눠 곱해 개수를 구한다.
시간복잡도: O(1)
"""


def solution(box, n):
    return (box[0] // n) * (box[1] // n) * (box[2] // n)
