"""
문제: 가위 바위 보
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120839
유형: 조건문
소요 시간: 2분
결과: 성공
접근 방법: if 문 사용
시간복잡도: O(N)
"""


def solution(rsp):
    answer = []

    for ch in rsp:
        if ch == "2":
            answer.append("0")
        elif ch == "0":
            answer.append("5")
        else:
            answer.append("2")

    return "".join(answer)
