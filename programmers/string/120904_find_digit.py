"""
문제: 숫자 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120904
유형: 문자열
소요 시간: 15분 초과 → 4분(1일) → 4분(3일) → 4분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 숫자를 문자열로 만들어 한 자리씩 접근할 수 있도록 형변환한다.
시간복잡도: O(log N)
"""


# 1. num, k를 문자열로 바꾼다.
# 2. 문자열로 바꾼 num에서 문자열로 바꾼 k를 찾는다.
def solution(num, k):
    for i, ch in enumerate(str(num)):
        if ch == str(k):
            return i + 1

    return -1
