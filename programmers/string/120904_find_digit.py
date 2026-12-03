"""
문제: 숫자 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120904
유형: 문자열
소요 시간: 15분 초과 → 4분(1일) → 4분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 숫자를 문자열로 만들어 한 자리씩 접근할 수 있도록 형변환한다.
시간복잡도: O(N)
"""


# 1. num 안에서 k를 찾기 위해 num을 문자열로 형변환한다.
# 2. 문자열로 변환한 num을 문자로 순회하면서 k가 있는지 찾는다.
# 3. 만약 k가 있다면 인덱스 + 1로 현재 자리 수를 반환한다.
# 4. 만약 k가 num 안에 없으면 -1을 반환한다.
def solution(num, k):
    for i, ch in enumerate(str(num)):
        if ch == str(k):
            return i + 1

    return -1
