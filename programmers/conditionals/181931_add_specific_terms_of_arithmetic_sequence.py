"""
문제: 등차수열의 특정한 항만 더하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181931
유형: 조건문
소요 시간: 5분
결과: 성공
접근 방법: included의 원소에 따라 분기한다.
시간복잡도: O(N)
"""


# 1. 정답 정수를 0으로 초기화한다.
# 2. included의 원소를 차례로 순회한다.
# 3. 만약 원소가 true이면 a를 정답 정수에 더한다.
# 4. a에 d를 더한다.
# 5. 정답 정수를 반환한다.
def solution(a, d, included):
    answer = 0

    for is_include in included:
        if is_include:
            answer += a

        a += d

    return answer
