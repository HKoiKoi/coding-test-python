"""
문제: 짝수 홀수 개수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120824
유형: 배열
소요 시간: 3분
결과: 성공
접근 방법: for 문과 if 문을 적절히 사용한다.
시간복잡도: O(N)
"""


def solution(num_list):
    answer = [0, 0]

    for num in num_list:
        if num % 2 == 0:
            answer[0] += 1
        else:
            answer[1] += 1

    return answer
