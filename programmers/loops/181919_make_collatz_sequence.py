"""
문제: 콜라츠 수열 만들기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181919
유형: 반복문
소요 시간: 6분
결과: 성공
접근 방법: while문 사용
시간복잡도: O(log N)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. n이 1이 될 때까지 순회한다.
# 3. 정답 배열에 n을 추가한다.
# 3. 만약 n이 짝수이면 2로 나눈 값을 n에 대입한다.
# 4. 만약 n이 홀수라면 3을 곱하고 1을 더한 값을 n에 대입한다.
# 5. 1이 남았으므로 1을 정답 배열에 추가한 후 반환한다.
def solution(n):
    answer = []

    while n > 1:
        answer.append(n)

        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1

    answer.append(1)

    return answer
