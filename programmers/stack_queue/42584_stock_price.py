"""
문제: 주식가격
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42584
유형: 스택/큐
소요 시간: 45분 초과
결과: 풀이 참고
접근 방법: 주식 시장의 시간을 스택에 넣고 빼며 가격이 떨어지지 않은 기간을 계산한다.
시간복잡도: O(N)
"""


# 1. 정답 배열을 prices의 크기 만큼 0으로 초기화한다.
# 2. 과거 시간을 저장할 스택을 추가한다.
# 3. 0부터 prices의 길이만큼 반복한다.
# 4. 스택이 비어있지 않고 스택의 마지막 시간의 주식 가격이 현재 시간의 주식보다 큰지 반복하여 체크한다.
# 5. 가격이 떨어졌다면 정답 배열의 현재 시간의 값을 현재 시간 - 마지막 시간으로 대입하고 스택에서 마지막 시간을 제거한다.
# 6. 스택이 비어있거나 스택의 마지막 시간의 주식 가격이 현재 시간의 주식보다 크지 않으면 스택에 현재 시간을 추가한다.
# 7. 0부터 prices의 길이만큼 반복을 완료했다면 주식 시간동안 가격이 떨어지지 않은 것이므로 prices의 크기 - 1에서 스택의 남은 시간만큼 빼서 정답 배열의 해당 초에 대입한다.
# 8. 정답 배열을 반환한다.
def solution(prices):
    answer = [0] * len(prices)
    past_seconds = []

    for i in range(len(prices)):
        while past_seconds and prices[past_seconds[-1]] > prices[i]:
            second = past_seconds.pop()
            answer[second] = i - second

        past_seconds.append(i)

    while past_seconds:
        second = past_seconds.pop()
        answer[second] = len(prices) - 1 - second

    return answer
