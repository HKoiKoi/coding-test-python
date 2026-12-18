"""
문제: 조건에 맞게 수열 변환하기 1
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181882
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: enumerate()를 사용한다.
시간복잡도: O(N)
"""


# 1. arr을 순회한다.
# 2. 만약 50보다 크거나 같고 짝수라면 2로 나눈다.
# 3. 만약 50보다 작고 홀수라면 2를 곱한다.
# 4. arr을 반환한다.
def solution(arr):
    for i, num in enumerate(arr):
        if num >= 50 and num % 2 == 0:
            arr[i] //= 2
        elif num < 50 and num % 2 != 0:
            arr[i] *= 2

    return arr
