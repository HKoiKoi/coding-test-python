"""
문제: 최빈값 구하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120812
유형: 배열
소요 시간: 13분
결과: 성공
접근 방법: set()으로 중복을 제거해서 딕셔너리로 빈도수를 구한다. 그 후 찾아서 여러 개면 -1, 그렇지 않으면 최빈값을 반환한다.
시간복잡도: O(N)
"""


# 1. 각 원소의 빈도수를 저장한다.
# 2. 만약 최고 빈도수가 한 개라면 그 원소를 반환한다.
# 3. 두 개 이상이면 -1을 반환한다.
def solution(array):
    numbers = set(array)
    counts = dict()

    for number in numbers:
        counts[number] = 0

    for number in array:
        counts[number] += 1

    max_count = 0

    for val in counts.values():
        if val > max_count:
            max_count = val

    max_numbers = []

    for key, val in counts.items():
        if val == max_count:
            max_numbers.append(key)

    return max_numbers[0] if len(max_numbers) == 1 else -1
