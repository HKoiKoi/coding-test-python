"""
문제: 수열과 구간 쿼리 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181923
유형: 반복문
소요 시간: 14분
결과: 성공
접근 방법: for문을 사용하여 쿼리를 수행한다.
시간복잡도: O(N * K)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. queries의 원소를 s, e, k로 순회한다.
# 3. s, e 범위 중 k보다 크면서 가장 작은 원소를 담기 위한 변수를 -1로 초기화한다.
# 4. arr 배열의 s, e 범위를 순회한다.
# 5. 만약 해당 숫자가 k보다 크다면 k보다 크면서 가장 작은 원소가 -1이거나 k보다 크면서 가장 작은 원소보다 현재 숫자가 큰지 확인한다.
# 6. 만약 두 조건에 해당하면 k보다 크면서 가장 작은 원소를 현재 숫자로 지정한다.
# 7. k보다 크면서 가장 작은 원소를 정답 배열에 추가한다.
# 8. 정답 배열을 반환한다.
def solution(arr, queries):
    answer = []

    for s, e, k in queries:
        min_num = -1

        for num in arr[s:e + 1]:
            if num > k:
                if min_num == -1 or min_num > num:
                    min_num = num

        answer.append(min_num)

    return answer
