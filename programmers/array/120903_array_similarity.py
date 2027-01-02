"""
문제: 배열의 유사도
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120903
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: s1에서 문자열을 추출하여 s2에 있으면 정답을 1 증가한다.
시간복잡도: O(N * M)
"""


def solution(s1, s2):
    answer = 0

    for s in s1:
        if s in s2:
            answer += 1

    return answer
