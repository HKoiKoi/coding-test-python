"""
문제: 조건에 맞게 수열 변환하기 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181881
유형: 배열
소요 시간: 15분 초과 → 10분(1일) → 6분(3일) → 7분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 무한 반복을 통해 원하는 결과가 나올 때까지 반복한다.
시간복잡도: O(N)
"""


# 1. x를 0으로 초기화한다.
# 2. 무한 루프를 돌며 arr(x) == arr(x + 1)인지 로직을 돌며 비교한다.
# 3. arr(x + 1)을 담게 될 다음 배열을 빈 배열로 초기화한다.
# 4. arr의 원소를 순회한다.
# 5. 만약 arr의 원소가 50 이상이고 짝수이면 arr의 원소를 2로 나눈다.
# 6. 만약 arr의 원소가 50 미만이고 홀수이면 arr의 원소를 2로 곱하고 1을 더한다.
# 7. 다음 배열에 로직을 돌린 arr의 원소를 추가한다.
# 8. 만약 현재 배열과 다음 배열이 같다면 x를 반환한다.
# 9. 그렇지 않다면 다음 루프를 돌려야 하기 때문에 다음 배열이 현재 배열이 되기 때문에 arr에 다음 배열을 대입한다.
# 10. 그리고 x를 1 증가한다.
def solution(arr):
    x = 0

    while True:
        next = []

        for num in arr:
            if num >= 50 and num % 2 == 0:
                num //= 2
            elif num < 50 and num % 2 != 0:
                num = num * 2 + 1

            next.append(num)

        if next == arr:
            return x

        arr = next
        x += 1
