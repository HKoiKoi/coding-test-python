"""
문제: 수 조작하기 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181925
유형: 조건문
소요 시간: 7분
결과: 성공
접근 방법: 딕셔너리로 numLog의 크기 변화에 따른 명령어를 저장한다.
시간복잡도: O(N)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. 변화하는 크기에 따른 명령어를 딕셔너리로 만든다.
# 3. 1부터 numLog의 길이까지 순회한다.
# 4. 현재 numLog의 값과 이전 numLog의 값을 뺴 크기 변화를 구한다.
# 5. 그 변화를 딕셔너리에서 추출해 명령어를 정답 배열에 추가한다.
# 6. 배열을 문자열로 이어 붙여 반환한다.
def solution(numLog):
    answer = []
    command_dict = {1: "w", -1: "s", 10: "d", -10: "a"}

    for i in range(1, len(numLog)):
        answer.append(command_dict[numLog[i] - numLog[i - 1]])

    return "".join(answer)
