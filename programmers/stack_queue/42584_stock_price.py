"""
문제: 주식가격
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42584
유형: 스택/큐
소요 시간: 45분 초과 → 25분(1일) → 18분(3일) → 12분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: 주식 시장의 시간을 스택에 넣고 빼며 가격이 떨어지지 않은 기간을 계산한다.
시간복잡도: O(N)
"""


# 1. prices의 크기를 변수로 저장한다.
# 2. 정답 배열을 prices의 크기만큼 0으로 초기화한다.
# 3. 이전 시간들을 저장할 스택을 빈 배열로 초기화한다.
# 4. prices의 크기만큼 순회한다.
# 5. 스택이 존재하고 현재 시간의 가격이 이전 시간의 가격보다 작다면 정답 배열의 이전 시간 원소값을 현재 시간 - 이전 시간으로 대입하고 스택에서 이전 시간을 빼는 과정을 반복한다.
# 6. 스택에 현재 시간을 추가한다.
# 7. 반복문을 빠져나와 스택이 남아있다면 prices의 크기 - 1에서 스택의 마지막 시간을 뽑아 빼서 해당 시간의 원소값으로 넣는다.
# 8. 정답 배열을 반환한다.
def solution(prices):
    length = len(prices)
    answer = [0] * length
    seconds = []

    for i in range(length):
        while seconds and prices[seconds[-1]] > prices[i]:
            second = seconds.pop()
            answer[second] = i - second

        seconds.append(i)

    while seconds:
        second = seconds.pop()
        answer[second] = length - 1 - second

    return answer
