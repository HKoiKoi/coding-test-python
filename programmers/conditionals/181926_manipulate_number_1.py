"""
문제: 수 조작하기 1
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181926
유형: 조건문
소요 시간: 5분
결과: 성공
접근 방법: 딕셔너리로 control의 문자에 따른 크기 변화를 저장한다.
시간복잡도: O(N)
"""


# 1. control의 원소에 따라 바뀌는 n의 크기를 딕셔너리로 만든다.
# 2. control의 원소를 순회한다.
# 3. control의 원소를 딕셔너리에서 찾아 n에 더한다.
# 4. n을 반환한다.
def solution(n, control):
    command = {"w": 1, "s": -1, "d": 10, "a": -10}

    for c in control:
        n += command[c]

    return n
