"""
문제: 가까운 수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120890
유형: 구현 ⋅ 시뮬레이션
소요 시간: 5분
결과: 성공
접근 방법: 정렬 후 차이를 확인하여 가장 적은 차이의 인덱스의 원소를 반환한다.
시간복잡도: O(N log N)
"""


def solution(array, n):
    array.sort()
    diff = [abs(number - n) for number in array]

    return array[diff.index(min(diff))]
