"""
문제: 진료순서 정하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120835
유형: 구현 ⋅ 시뮬레이션
소요 시간: 8분
결과: 성공
접근 방법: index 메서드 사용
시간복잡도: O(N^2)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. emergency를 내림차순 정렬을 한 배열을 만든다.
# 3. emergency를 순회한다.
# 4. 내림차순 정렬을 한 배열에서 인덱스를 찾아 1을 더한 뒤 정답 배열에 추가한다.
# 5. 정답 배열을 반환한다.
def solution(emergency):
    answer = []

    priority = sorted(emergency, reverse=True)

    for i in range(len(emergency)):
        answer.append(priority.index(emergency[i]) + 1)

    return answer
