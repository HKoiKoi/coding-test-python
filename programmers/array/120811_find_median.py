"""
문제: 중앙값 구하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120811
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: sort()로 오름차순 정렬하고 정수 나눗셈으로 중앙값의 인덱스를 구해 반환
시간복잡도: O(N log N)
"""


# 1. array를 오름차순 정렬한다.
# 2. array의 길이의 절반의 정수값을 반환한다.
def solution(array):
    array.sort()

    return array[len(array) // 2]
