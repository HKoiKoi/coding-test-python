"""
문제: 마지막 두 원소
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181927
유형: 조건문
소요 시간: 4분
결과: 성공
접근 방법: 음수 인덱스를 사용하여 마지막 원소와 그 전 원소를 구한다.
시간복잡도: O(1)
"""


# 1. 만약 마지막 원소가 그 전 원소보다 크다면 마지막 원소에서 그 전 원소를 뺀 값을 num_list에 추가한다.
# 2. 그렇지 않다면 마지막 원소에 2를 곱한 후 num_list에 추가한다.
# 3. num_list를 반환한다.
def solution(num_list):
    num_list.append(num_list[-1] - num_list[-2] if num_list[-2] < num_list[-1] else num_list[-1] * 2)

    return num_list
