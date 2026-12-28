"""
문제: 배열에서 문자열 대소문자 변환하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181875
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: enumerate() 메서드를 사용하여 인덱스에 따라 분기한다.
시간복잡도: O(N * M)
"""


def solution(strArr):
    answer = []

    for i, s in enumerate(strArr):
        if i % 2 == 0:
            answer.append(s.lower())
        else:
            answer.append(s.upper())

    return answer
