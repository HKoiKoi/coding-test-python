"""
문제: 실패율
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42889
유형: 배열
소요 시간: 30분 초과 → 15분(1일) → 12분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: 실패율을 딕셔너리로 저장하고 실패율 내림차순, 스테이지 번호 오름차순으로 키만 반환한다.
시간복잡도: O(M + N log N)
"""


# 1. 스테이지별 실패율을 담을 딕셔너리를 만든다.
# 2. 스테이지별 도달했으나 아직 클리어하지 못한 플레이어의 수를 N + 2의 크기만큼 0으로 초기화한다.
# 3. 플레이어의 수를 stages의 길이로 초기화한다.
# 4. stages를 돌며 스테이지별 아직 클리어하지 못한 플레이어의 수를 구한다.
# 5. 1부터 N까지 반복한다.
# 6. 만약 플레이어의 수가 0이면 해당 스테이지의 실패율은 0으로 한다.
# 7. 그렇지 않다면 스테이지별 실패율을 구하고 플레이어의 수에서 현재 스테이지를 클리어하지 못하는 플레이어의 수를 뺀다.
# 8. 실패율이 높은 순으로, 스테이지의 번호가 낮은 순으로 정렬하여 스테이지 번호만 추출하여 반환한다.
def solution(N, stages):
    failures = {}
    stay_players = [0] * (N + 2)
    players = len(stages)

    for stage in stages:
        stay_players[stage] += 1

    for i in range(1, N + 1):
        if players == 0:
            failures[i] = 0
        else:
            failures[i] = stay_players[i] / players
            players -= stay_players[i]

    return sorted(failures, key=lambda stage: (-failures[stage], stage))
