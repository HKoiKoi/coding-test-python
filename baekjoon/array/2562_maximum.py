"""
문제: 최댓값
링크: https://acmicpc.net/problem/2562
유형: 배열
소요 시간: 5분
결과: 성공
접근 방법: 제너레이터와 튜플로 비교하여 max 값과 그 인덱스를 찾습니다.
시간복잡도: O(N)
"""

import sys

input = sys.stdin.readline

max_num, max_num_idx = max((int(input()), i) for i in range(1, 10))

print(max_num)
print(max_num_idx)
