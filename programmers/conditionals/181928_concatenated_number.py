"""
문제: 이어 붙인 수
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181928
유형: 조건문
소요 시간: 5분
결과: 성공
접근 방법: 숫자를 이어 붙이는 방법을 10을 곱하는 것으로 해결
시간복잡도: O(N)
"""


# 1. 홀수를 이어 붙이기 위한 변수와 짝수를 이어 붙이기 위한 변수를 0으로 초기화한다.
# 2. num_list의 숫자를 순회한다.
# 3. 만약 홀수인지 짝수인지 분기한다.
# 4. 변수에 10을 곱하고 숫자를 더한다.
# 5. 두 변수를 더한 후 반환한다.
def solution(num_list):
    odd = 0
    even = 0

    for num in num_list:
        if num % 2 == 0:
            even = even * 10 + num
        else:
            odd = odd * 10 + num

    return odd + even
