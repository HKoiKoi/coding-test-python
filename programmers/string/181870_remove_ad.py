"""
문제: ad 제거하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181870
유형: 문자열
소요 시간: 2분
결과: 성공
접근 방법: ad를 찾아서 존재하면 빼고 존재하지 않으면 배열에 넣는다.
시간복잡도: O(N * M)
"""


def solution(strArr):
    return [s for s in strArr if s.find("ad") == -1]
