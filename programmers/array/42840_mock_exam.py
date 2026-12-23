"""
문제: 모의고사
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42840
유형: 배열
소요 시간: 9분
결과: 성공
접근 방법: 이차원 배열을 사용한다.
시간복잡도: O(N)
"""


# 1. 각 채점 결과를 저장할 길이 3의 배열을 0으로 초기화한다.
# 2. 각 수포자들의 찍기 방법을 이차원 배열로 만든다.
# 3. answers를 순회한다.
# 4. 만약 1번 수포자가 정답을 맞추면 채점 결과의 0번 인덱스를 1 증가한다.
# 5. 만약 2번 수포자가 정답을 맞추면 채점 결과의 1번 인덱스를 1 증가한다.
# 6. 만약 3번 수포자가 정답을 맞추면 채점 결과의 2번 인덱스를 1 증가한다.
# 7. 제일 많이 맞은 점수를 변수로 추출한다.
# 8. 채점 결과 배열을 돌면서 제일 많이 맞은 점수와 동일한 인덱스에 1을 더해 배열에 넣고 반환한다.
def solution(answers):
    result = [0] * 3
    methods = [
        [1, 2, 3, 4, 5],
        [2, 1, 2, 3, 2, 4, 2, 5],
        [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    ]

    for i, answer in enumerate(answers):
        if answer == methods[0][i % 5]:
            result[0] += 1

        if answer == methods[1][i % 8]:
            result[1] += 1

        if answer == methods[2][i % 10]:
            result[2] += 1

    max_result = max(result)

    return [i + 1 for i in range(len(result)) if max_result == result[i]]
