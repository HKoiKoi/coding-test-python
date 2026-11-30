"""
문제: 공배수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181936
유형: 연산
소요 시간: 1분
결과: 성공
접근 방법: 삼항 연산자로 분기하고 and 연산자로 조건 전부 만족하는지 확인
시간복잡도: O(1)
"""


# 1. number가 n의 배수인지 체크한다.
# 2. number가 m의 배수인지 체크한다.
# 3. 둘 다의 배수이면 공배수이므로 1을, 그렇지 않다면 0을 반환한다.
def solution(number, n, m):
    return 1 if number % n == 0 and number % m == 0 else 0
