"""
문제: 행렬의 곱셈
링크: https://school.programmers.co.kr/learn/courses/30/lessons/12949
유형: 배열
소요 시간: 45분 초과 → 8분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 3중 반복문을 사용하여 행렬의 곱셈 공식을 사용한다.
시간복잡도: O(N * M * K)
"""


# 1. 정답 배열을 arr1의 열의 크기와 arr2의 행의 크기를 곱해 0으로 초기화한다.
# 2. arr1의 열의 크기만큼 반복한다.
# 3. arr2의 행의 크기만큼 반복한다.
# 4. arr1의 행의 크기만큼 반복한다.
# 5. 정답 배열의 행렬을 행렬의 곱셈 공식을 사용하여 곱하고 더하여 만든다.
# 6. 정답 배열을 반환한다.
def solution(arr1, arr2):
    answer = [[0] * len(arr2[0]) for _ in range(len(arr1))]

    for i in range(len(arr1)):
        for j in range(len(arr2[0])):
            for k in range(len(arr1[0])):
                answer[i][j] += arr1[i][k] * arr2[k][j]

    return answer
