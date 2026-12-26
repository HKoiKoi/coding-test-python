"""
문제: 주식가격
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42584
유형: 스택/큐
소요 시간: 45분 초과 → 25분(1일) → 18분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 주식 시장의 시간을 스택에 넣고 빼며 가격이 떨어지지 않은 기간을 계산한다.
시간복잡도: O(N)
"""


# 1. 정답 배열을 prices의 크기만큼 0으로 초기화한다.
# 2. 과거의 시간을 저장할 스택을 빈 배열로 초기화한다.
# 3. prices의 길이만큼 순회한다.
# 4. 만약 과거의 시간을 저장한 스택이 존재하고 제일 최근의 주식 가격보다 현재 시간의 주식 가격이 커질 때까지 반복한다.
# 5. 현재 시간의 가격이 더 낮으면 가격이 떨어진 것이므로 과거 시간을 저장한 스택에서 제거하고 해당 시간을 현재 시간에서 빼서 해당 시간의 배열 값에 대입한다.
# 6. 최근의 주식 가격이 현재 시간의 주식 가격보다 커졌다면 과거 시간을 저장한 스택에 현재 시간을 추가한다.
# 7. 반복문을 빠져 나왔음에도 과거 시간 스택이 남아있다면 하나씩 빼면서 prices의 길이에서 1을 뺀 수에 시간을 빼서 정답 배열의 값에 대입한다.
# 8. 정답 배열을 반환한다.
def solution(prices):
    answer = [0] * len(prices)
    seconds = []

    for i in range(len(prices)):
        while seconds and prices[seconds[-1]] > prices[i]:
            second = seconds.pop()
            answer[second] = i - second

        seconds.append(i)

    while seconds:
        second = seconds.pop()

        answer[second] = len(prices) - 1 - second

    return answer
