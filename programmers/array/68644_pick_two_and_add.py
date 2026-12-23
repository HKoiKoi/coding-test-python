"""
문제: 두 개 뽑아서 더하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/68644
유형: 배열
소요 시간: 14분
결과: 성공
접근 방법: 이중 for문과 중복 제거를 위해 셋을 사용한다.
시간복잡도: O(N^2 log N)
"""


def solution(numbers):
    answer = set()

    for i in range(len(numbers) - 1):
        for j in range(i + 1, len(numbers)):
            answer.add(numbers[i] + numbers[j])

    return sorted(answer)
