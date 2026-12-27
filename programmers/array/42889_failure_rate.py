"""
문제: 실패율
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42889
유형: 배열
소요 시간: 30분 초과
결과: 풀이 참고
접근 방법: 실패율을 딕셔너리로 저장하고 실패율 내림차순, 스테이지 번호 오름차순으로 키만 반환한다.
시간복잡도: O(M + N log N)
"""


# 1. 플레이어의 수를 stages의 크기로 초기화한다.
# 2. 도달했으나 아직 클리어하지 못한 플레이어의 수를 N + 2 크기의 배열로 0으로 초기화한다.
# 3. 각 스테이지의 실패율을 빈 딕셔너리로 초기화한다.
# 4. stages를 순회하며 도달했으나 아직 클리어하지 못한 플레이어의 수 배열을 만든다.
# 5. 1부터 N까지 순회하며 실패율을 만든다.
# 6. 만약 플레이어의 수가 0이라면 해당 스테이지의 실패율은 0으로 한다.
# 7. 그렇지 않다면 현재 스테이지의 실패율을 도달했으나 아직 클리어하지 못한 플레이어의 수를 (현재 스테이지에 도달한) 플레이어 수로 나눠 저장한다.
# 8. 플레이어의 수에서 도달했으나 아직 클리어하지 못한 플레이어의 수를 빼서 저장한다.
# 9. 반복문을 빠져나오면 실패율이 높은 순서로, 같은 실패율은 낮은 스테이지로 정렬해서 키만 추출해 반환한다.
def solution(N, stages):
    players = len(stages)
    stay_players = [0] * (N + 2)
    failures = {}

    for stage in stages:
        stay_players[stage] += 1

    for i in range(1, N + 1):
        if players == 0:
            failures[i] = 0
        else:
            failures[i] = stay_players[i] / players
            players -= stay_players[i]

    return sorted(failures, key=lambda stage: (-failures[stage], stage))
