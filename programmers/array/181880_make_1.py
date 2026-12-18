"""
문제: 1로 만들기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181880
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: 홀수일 때 1을 빼고 2로 나누는 것은 정수 나눗셈을 한 것과 결과가 같다.
시간복잡도: O(N log N)
"""


def solution(num_list):
    answer = 0

    for num in num_list:
        while num > 1:
            num //= 2
            answer += 1

    return answer
