"""
문제: 배열 만들기 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181921
유형: 반복문
소요 시간: 15분 초과 → 6분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: set을 사용하여 부분 칩합을 체크한다.
시간복잡도: O(N)
"""


def solution(l, r):
    answer = []

    for i in range(l, r + 1):
        if set(str(i)) <= {"0", "5"}:
            answer.append(i)

    return answer if answer else [-1]
