"""
문제: 주사위 게임 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181930
유형: 조건문
소요 시간: 15분 초과
결과: 풀이 참고
접근 방법: a, b, c가 몇 개가 같은지를 set으로 체크한다.
시간복잡도: O(1)
"""


# 1. 정답 정수를 a + b + c로 초기화한다.
# 2. a, b, c가 같은게 몇 개인지를 확인하기 위한 셋으로 만들고 길이를 저장한다.
# 3. 만약 길이가 1이라면 모두 같으므로 (3 * a ** 2) * (3 * a ** 3)을 정답 정수에 곱한다.
# 4. 만약 길이가 2라면 a ** 2 + b ** 2 + c ** 2를 정답 정수에 곱한다.
# 5. 정답 정수를 반환한다.
def solution(a, b, c):
    answer = a + b + c
    length = len({a, b, c})

    if length == 1:
        answer *= (3 * a ** 2) * (3 * a ** 3)
    elif length == 2:
        answer *= a ** 2 + b ** 2 + c ** 2

    return answer
