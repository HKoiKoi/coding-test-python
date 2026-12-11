"""
문제: 접두사인지 확인하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181906
유형: 문자열
소요 시간: 1분
결과: 성공
접근 방법: is_prefix의 길이만큼 잘라 is_prefix와 비교하여 같으면 1 아니면 0 반환
시간복잡도: O(N)
"""


def solution(my_string, is_prefix):
    return 1 if my_string[:len(is_prefix)] == is_prefix else 0
