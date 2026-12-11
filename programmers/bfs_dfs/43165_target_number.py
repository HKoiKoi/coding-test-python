"""
문제: 타겟 넘버
링크: https://school.programmers.co.kr/learn/courses/30/lessons/43165
유형: BFS/DFS
소요 시간: 28분
결과: 성공
접근 방법: dfs 사용
시간복잡도: O(2^N)
"""


# 1. 깊이 우선 탐색을 위해 내부 함수를 만든다.
# 2. 만약 현재 인덱스와 numbers의 길이가 같다면 현재 값이 target과 동일한지 판단한다.
# 3. 만약 현재 값이 target과 동일하다면 1을, 그렇지 않다면 0을 반환한다.
# 4. +를 하는 경우와 -를 하는 경우를 dfs로 재귀 호출하여 더한 후 반환한다.
# 5. dfs를 처음엔 현재 인덱스 0, 현재 값 0으로 호출한 후 반환한다.
def solution(numbers, target):
    def dfs(curr_idx, curr_sum):
        if curr_idx == len(numbers):
            return 1 if curr_sum == target else 0

        return dfs(curr_idx + 1, curr_sum + numbers[curr_idx]) + dfs(curr_idx + 1, curr_sum - numbers[curr_idx])

    return dfs(0, 0)
