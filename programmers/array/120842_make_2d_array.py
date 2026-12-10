"""
문제: 2차원으로 만들기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120842
유형: 배열
소요 시간: 4분
결과: 성공
접근 방법: 인덱스 슬라이싱 사용
시간복잡도: O(N)
"""


def solution(num_list, n):
    left = 0
    right = n
    answer = []

    while right <= len(num_list):
        answer.append(num_list[left:right])
        left += n
        right += n

    return answer
