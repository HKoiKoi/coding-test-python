"""
문제: 문자열 겹쳐쓰기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181943
유형: 연산
소요 시간: 1분
결과: 성공
접근 방법: 인덱스 슬라이싱을 통해 풀이한다.
시간복잡도: O(N)
"""


def solution(my_string, overwrite_string, s):
    return my_string[:s] + overwrite_string + my_string[s + len(overwrite_string):]
