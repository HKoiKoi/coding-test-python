"""
문제: 행렬의 곱셈
링크: https://school.programmers.co.kr/learn/courses/30/lessons/12949
유형: 배열
소요 시간: 45분 초과
결과: 풀이 참고
접근 방법: 3중 반복문을 사용하여 행렬의 곱셈 공식을 사용한다.
시간복잡도: O(N * M * K)
"""


# answer[i][j] = 0부터 k-1까지 arr1[i][k] * arr2[k][j]
def solution(arr1, arr2):
    answer = [[0] * len(arr2[0]) for _ in range(len(arr1))]

    for i in range(len(arr1)):
        for j in range(len(arr2[0])):
            for k in range(len(arr1[0])):
                answer[i][j] += arr1[i][k] * arr2[k][j]

    return answer
