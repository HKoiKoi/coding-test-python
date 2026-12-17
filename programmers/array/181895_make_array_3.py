"""
문제: 배열 만들기 3
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181895
유형: 배열
소요 시간: 4분
결과: 성공
접근 방법: intervals를 돌며 정답 배열에 append하는게 아니라 덧셈 연산을 통해 값을 추가한다.
시간복잡도: O(N * M)
"""


# 1. 정답을 담을 배열을 빈 배열로 초기화한다.
# 2. intervals에서 a, b를 뽑아내 반복한다.
# 3. arr의 a번째 인덱스부터 b번째 인덱스까지 잘라낸 배열을 정답 배열에 더한다.
# 4. 반복문을 빠져나오면 정답 배열을 반환한다.
def solution(arr, intervals):
    answer = []

    for a, b in intervals:
        answer += arr[a:b + 1]

    return answer
