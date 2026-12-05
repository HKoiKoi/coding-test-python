"""
문제: 배열 만들기 4
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181918
유형: 반복문
소요 시간: 5분
결과: 성공
접근 방법: while 문 사용
시간복잡도: O(N)
"""


# 1. i를 0으로, stk를 빈 배열로 초기화한다.
# 2. i가 arr의 길이랑 같아질 때까지 반복한다.
# 3. 만약 stk가 빈 배열이면 arr[i]를 추가하고 i를 1 증가한다.
# 4. 만약 stk에 원소가 있고 stk의 마지막 원소가 arr[i]보다 작으면 arr[i]를 stk에 추가하고 i를 1 증가한다.
# 5. 만약 stk에 원소가 있는데 stk의 마지막 원소가 arr[i]보다 크거나 같으면 stk의 마지막 원소를 stk에서 제거한다.
# 6. stk를 반환한다.
def solution(arr):
    stk = []
    i = 0

    while i < len(arr):
        if not stk:
            stk.append(arr[i])
            i += 1
            continue

        if stk[-1] < arr[i]:
            stk.append(arr[i])
            i += 1
        else:
            stk.pop()

    return stk
