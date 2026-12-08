"""
문제: 주사위 게임 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181930
유형: 조건문
소요 시간: 15분 초과 → 5분(1일) → 4분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: a, b, c가 몇 개가 같은지를 set으로 체크한다.
시간복잡도: O(1)
"""


# 1. a, b, c가 몇 개가 같은지 체크하기 위해 셋으로 중복 제거하고 길이를 구한다.
# 2. 만약 길이가 1이라면 a, b, c 모두 동일한 숫자이므로 (3 * a) * (3 * a ** 2) * (3 * a ** 3)을 반환한다.
# 3. 만약 길이가 2라면 a, b, c 중 두 숫자만 동일하므로 (a + b + c) * (a ** 2 + b ** 2 + c ** 2)을 반환한다.
# 4. 만약 길이가 3이라면 a, b, c 모두 다르기 때문에 a + b + c를 반환한다.
def solution(a, b, c):
    length = len({a, b, c})

    if length == 1:
        return (3 * a) * (3 * a ** 2) * (3 * a ** 3)
    elif length == 2:
        return (a + b + c) * (a ** 2 + b ** 2 + c ** 2)
    else:
        return a + b + c
