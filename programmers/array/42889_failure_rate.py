"""
문제: 실패율
링크: https://school.programmers.co.kr/learn/courses/30/lessons/42889
유형: 배열
소요 시간: 30분 초과 → 15분(1일)
결과: 풀이 참고 → 성공(1일)
접근 방법: 실패율을 딕셔너리로 저장하고 실패율 내림차순, 스테이지 번호 오름차순으로 키만 반환한다.
시간복잡도: O(M + N log N)
"""


# 1. 플레이어의 수를 stages의 길이로 초기화한다.
# 2. 각 스테이지별 클리어하지 못한 플레이어의 수를 N + 2의 크기의 배열을 0으로 초기화한다.
# 3. 각 스테이지별 실패율을 빈 딕셔너리로 초기화한다.
# 4. stages를 순회하며 각 스테이지별 클리어하지 못한 플레이어의 수를 저장한다.
# 5. 1부터 N까지 반복한다.
# 6. 만약 해당 스테이지에 도달한 플레이어가 없는 경우 해당 스테이지의 실패율은 0이다.
# 7. 그렇지 않다면 해당 스테이지의 실패율을 아직 클리어하지 못한 플레이어의 수를 스테이지에 도달한 플레이어의 수로 나눈다.
# 8. 실패율이 높은 순, 실패율이 같다면 스테이지가 낮은 순으로 정렬하여 반환한다.
def solution(N, stages):
    players = len(stages)
    stay = [0] * (N + 2)
    failures = {}
    
    for stage in stages:
        stay[stage] += 1

    for i in range(1, N + 1):
        if players == 0:
            failures[i] = 0
        else:
            failures[i] = stay[i] / players
            players -= stay[i]

    return sorted(failures, key=lambda stage: (-failures[stage], stage))
