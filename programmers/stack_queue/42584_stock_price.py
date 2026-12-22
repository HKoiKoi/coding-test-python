"""
문제: 주식가격
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42584
유형: 스택/큐
소요 시간: 45분 초과
결과: 풀이 참고
접근 방법: 주식 시장의 시간을 스택에 넣고 빼며 가격이 떨어지지 않은 기간을 계산한다.
시간복잡도: O(N)
"""


# 1. prices의 길이를 변수로 저장하고, 정답 배열은 0으로, 시간을 담을 스택은 빈 배열로 초기화한다.
# 2. 0부터 prices의 길이만큼 순회한다.
# 3. 스택이 비어있지 않고, 스택 맨 위 시간의 가격이 현재 가격보다 클 동안 반복한다.
# 4. 스택에서 해당 시간을 꺼내고, 현재 시간과의 차이를 정답 배열에 저장한다.
# 5. 현재 시간을 스택에 추가한다.
# 6. 순회가 끝난 뒤 스택에 남은 시간들은 끝까지 가격이 떨어지지 않은 것이므로, 스택이 빌 때까지 꺼내어 마지막 시간에서 뺀 값을 정답 배열에 기록한다.
# 7. 정답 배열을 반환한다.
def solution(prices):
    length = len(prices)
    answer = [0] * length
    stack = []

    for i in range(length):
        while stack and prices[stack[-1]] > prices[i]:
            top = stack.pop()
            answer[top] = i - top

        stack.append(i)

    while stack:
        top = stack.pop()
        answer[top] = length - 1 - top

    return answer
