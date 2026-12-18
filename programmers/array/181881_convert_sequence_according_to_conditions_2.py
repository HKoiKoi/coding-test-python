"""
문제: 조건에 맞게 수열 변환하기 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181881
유형: 배열
소요 시간: 15분 초과 → 10분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 무한 반복을 통해 원하는 결과가 나올 때까지 반복한다.
시간복잡도: O(N)
"""


# 1. x를 0으로 초기화한다.
# 2. 원하는 x가 나올 때까지 무한 반복한다.
# 3. 변환환 배열을 빈 배열로 초기화한다.
# 4. 현재 배열의 원소를 순회하며 로직을 수행한다.
# 5. 만약 원소가 50보다 크거나 같고 짝수이면 2로 나눈 값을 변환한 배열에 추가한다.
# 6. 만약 원소가 50보다 작고 홀수라면 2를 곱하고 1을 더해 변환한 배열에 추가한다.
# 7. 그렇지 않다면 그냥 원소를 변환한 배열에 추가한다.
# 8. 만약 현재 배열과 변환한 배열이 같으면 x를 반환한다.
# 9. 원소 순회가 끝난 후 현재 배열(arr(x))에 변환한 배열(arr(x + 1))을 대입하고 x를 1 증가한다.
def solution(arr):
    x = 0

    while True:
        next_arr = []

        for num in arr:
            if num >= 50 and num % 2 == 0:
                next_arr.append(num // 2)
            elif num < 50 and num % 2 != 0:
                next_arr.append(num * 2 + 1)
            else:
                next_arr.append(num)

        if arr == next_arr:
            return x

        arr = next_arr
        x += 1
