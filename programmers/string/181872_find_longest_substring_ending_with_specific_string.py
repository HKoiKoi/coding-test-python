"""
문제: 특정 문자열로 끝나는 가장 긴 부분 문자열 찾기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181872
유형: 문자열
소요 시간: 15분 초과 → 2분(1일) → 1분(3일)
결과: 풀이 참고 → 성공(1일) → 성공(3일)
접근 방법: rfind() 메서드를 사용하여 끝에서부터 찾는다.
시간복잡도: O(N * M)
"""


def solution(myString, pat):
    return myString[:myString.rfind(pat) + len(pat)]
