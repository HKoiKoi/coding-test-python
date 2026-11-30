"""
문제: 조건 문자열
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181934
유형: 조건문
소요 시간: 3분
결과: 성공
접근 방법: if문으로 분기한다.
시간복잡도: O(1)
"""


# 1. ineq가 ">"일 때와 그렇지 않을 때를 분기한다.
# 2. 그 안에서 eq가 "="일 때와 그렇지 않을 때를 분기한다.
# 3. 분기에 맞춰 알맞은 수식의 값을 정수형으로 형변환하여 반환한다.
def solution(ineq, eq, n, m):
    if ineq == ">":
        if eq == "=":
            return int(n >= m)
        else:
            return int(n > m)
    else:
        if eq == "=":
            return int(n <= m)
        else:
            return int(n < m)
