"""
문제: 문자열 계산하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120902
유형: 문자열
소요 시간: 8분
결과: 성공
접근 방법: eval()을 사용하지 않고 계산한다.
시간복잡도: O(N)
"""


def solution(my_string):
    operation = my_string.split()
    answer = int(operation[0])

    for i in range(1, len(operation), 2):
        number = int(operation[i + 1])
        operator = operation[i]

        if operator == "+":
            answer += number
        else:
            answer -= number

    return answer
