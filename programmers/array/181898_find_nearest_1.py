"""
문제: 가까운 1 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181898
유형: 배열
소요 시간: 3분
결과: 성공
접근 방법: idx부터 arr의 끝 인덱스까지 반복하며 1이 있는지 찾는다.
시간복잡도: O(N)
"""


def solution(arr, idx):
    while idx < len(arr):
        if arr[idx] == 1:
            return idx

        idx += 1

    return -1
