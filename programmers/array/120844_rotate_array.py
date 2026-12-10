"""
문제: 배열 회전시키기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120844
유형: 배열
소요 시간: 8분
결과: 성공
접근 방법: 왼쪽 이동, 오른쪽 이동을 인덱스 변화로 처리
시간복잡도: O(N)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. numbers의 길이만큼 반복한다.
# 3. direction이 "right"이면 (idx + len(numbers) - 1) % len(numbers)를 통해 오른쪽으로 한 칸씩 이동하여 정답 배열에 추가한다.
# 4. 만약 "left"라면 (idx + 1) % len(numbers)를 통해 왼쪽으로 한 칸씩 이동하여 정답 배열에 추가한다.
# 5. 정답 배열을 반환한다.
def solution(numbers, direction):
    answer = []
    length = len(numbers)

    for i in range(length):
        if direction == "right":
            answer.append(numbers[(i + length - 1) % length])
        else:
            answer.append(numbers[(i + 1) % length])

    return answer
