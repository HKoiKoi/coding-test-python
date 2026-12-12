"""
문제: 배열 만들기 2
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181921
유형: 반복문
소요 시간: 15분 초과 → 6분(1일) → 6분(3일) → 9분(7일)
결과: 풀이 참고 → 성공(1일) → 성공(3일) → 성공(7일)
접근 방법: set을 사용하여 부분 칩합을 체크한다.
시간복잡도: O(N)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. l을 5의 배수로 만든다.
# 3. l부터 r까지 순회한다.
# 4. l을 문자열 셋으로 만든 후 {"0", "5"}의 부분 집합이면 정답 배열에 추가한다.
# 5. 순회를 종료한 후 만약 정답 배열이 비어있지 않다면 정답배열을, 그렇지 않다면 -1을 담아 반환한다.
def solution(l, r):
    answer = []
    l = l if l % 5 == 0 else l + (5 - l) % 5

    for i in range(l, r + 1):
        if set(str(i)) <= {"0", "5"}:
            answer.append(i)

    return answer if answer else [-1]
