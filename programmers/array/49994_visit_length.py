"""
문제: 방문 길이
링크: https://school.programmers.co.kr/learn/courses/30/lessons/49994
유형: 배열
소요 시간: 45분 초과
결과: 풀이 참고
접근 방법: 셋에 (현재, 다음)과 (다음, 현재)를 넣고 나중에 2로 나눠 반환한다.
시간복잡도: O(N)
"""


# 1. 명령어에 따른 x, y 변화량을 딕셔너리로 저장한다.
# 2. 방문한 길을 저장할 셋을 빈 셋으로 초기화한다.
# 3. 현재 x, y 좌표를 각각 0으로 초기화한다.
# 4. dirs를 순회한다.
# 5. 명령어의 x, y 변화량을 변수로 추출한다.
# 6. 현재 x, y 값에 변화량을 더해 새로운 좌표를 구한다.
# 7. 새로운 좌표가 -5와 5 사이를 벗어나면 다음 명령어로 넘어간다.
# 8. 방문한 길 셋에 (현재, 다음)과 (다음, 현재) 순서를 바꿔 양방향으로 모두 넣는다.
# 9. 현재 좌표를 새로운 좌표로 갱신한다.
# 10. 방문한 길 셋의 길이를 2로 나눠 반환한다.
def solution(dirs):
    commands = {"U": (0, 1), "D": (0, -1), "R": (1, 0), "L": (-1, 0)}
    visited = set()
    x, y = 0, 0

    for d in dirs:
        dx, dy = commands[d]
        nx, ny = x + dx, y + dy

        if not (-5 <= nx <= 5 and -5 <= ny <= 5):
            continue

        visited.add((x, y, nx, ny))
        visited.add((nx, ny, x, y))

        x, y = nx, ny

    return len(visited) // 2
