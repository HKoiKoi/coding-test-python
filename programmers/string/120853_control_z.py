"""
문제: 컨트롤 제트
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120853
유형: 문자열
소요 시간: 5분
결과:성공
접근 방법: 스택을 사용해 컨트롤 제트를 재현한다.
시간복잡도: O(N)
"""


# 1. 정답 변수를 0으로 초기화한다.
# 2. 더한 숫자를 저장할 스택을 빈 배열로 초기화한다.
# 3. 문자열을 공백을 기준으로 나눠 순회한다.
# 4. 만약 Z이면 스택에서 맨 마지막 숫자를 뽑아 정답 배열에서 뺀다.
# 5. 그렇지 않다면 정수로 형변환하여 정답 배열에 더하고 스택에 추가한다.
def solution(s):
    answer = 0
    stack = []

    for ch in s.split():
        if ch == "Z":
            answer -= stack.pop()
        else:
            number = int(ch)

            answer += number
            stack.append(number)

    return answer
