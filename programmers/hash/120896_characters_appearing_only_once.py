"""
문제: 한 번만 등장한 문자
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120896
유형: 해시
소요 시간: 5분
결과: 성공
접근 방법: Counter를 사용해서 몇 번 등장했는지 세서 계산한다.
시간복잡도: O(N + M log M)
"""

from collections import Counter


def solution(s):
    answer = []
    counter = Counter(s)

    for ch in counter.items():
        if ch[1] == 1:
            answer.append(ch[0])

    answer.sort()

    return "".join(answer)
