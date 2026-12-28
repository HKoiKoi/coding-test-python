"""
문제: A 강조하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181874
유형: 문자열
소요 시간: 4분
결과: 성공
접근 방법: "a", "A"인 경우만 "A"로 두고 그 외에는 소문자로 변경한다.
시간복잡도: O(N)
"""


def solution(myString):
    answer = []

    for ch in myString:
        if ch == "a" or ch == "A":
            answer.append("A")
        else:
            answer.append(ch.lower())

    return "".join(answer)
