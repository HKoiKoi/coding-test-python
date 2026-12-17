"""
문제: 첫 번째로 나오는 음수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181896
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: num_list의 길이만큼 반복하여 음수가 나오면 해당 인덱스를 반환한다.
시간복잡도: O(N)
"""


def solution(num_list):
    for i in range(len(num_list)):
        if num_list[i] >= 0:
            continue

        return i

    return -1
