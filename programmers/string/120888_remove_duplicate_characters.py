"""
문제: 중복된 문자 제거
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120888
유형: 문자열
소요 시간: 3분
결과: 성공
접근 방법: not in 을 사용해 없는 문자만 정답 배열에 추가한다.
시간복잡도: O(N^2)
"""


def solution(my_string):
    answer = []
    sets = set()

    for ch in my_string:
        if ch not in sets:
            sets.add(ch)

        answer.append(ch)

    return "".join(sets)
