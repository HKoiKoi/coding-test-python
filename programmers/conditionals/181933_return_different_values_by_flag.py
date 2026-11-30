"""
문제: flag에 따라 다른 값 반환하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181933
유형: 조건문
소요 시간: 1분
결과: 성공
접근 방법: 삼항 연산자로 flag를 분기한다.
시간복잡도: O(1)
"""


# 1. flag가 true일 때와 false일 떄를 분기한다.
# 2. flag가 true인 경우 a + b를 반환한다.
# 3. flag가 false인 경우 a - b를 반환한다.
def solution(a, b, flag):
    return a + b if flag else a - b
