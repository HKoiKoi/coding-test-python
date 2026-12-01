"""
문제: 숫자 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120904
유형: 문자열
소요 시간: 15분 초과 → 4분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 숫자를 문자열로 만들어 한 자리씩 접근할 수 있도록 형변환한다.
시간복잡도: O(N)
"""


def solution(num, k):
    for i, ch in enumerate(str(num)):
        if ch == str(k):
            return i + 1

    return -1
