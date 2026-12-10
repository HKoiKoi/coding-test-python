"""
문제: 문자열 여러 번 뒤집기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181913
유형: 문자열
소요 시간: 3분
결과: 성공
접근 방법: 슬라이싱 사용
시간복잡도: O(N * M)
"""


# 1. my_string을 배열로 변환한다.
# 2. queries의 원소를 s, e로 순회한다.
# 3. my_string의 인덱스 s부터 e까지 뒤집는다.
# 4. 순회를 마친 후 문자열로 형변환하여 반환한다.
def solution(my_string, queries):
    string_array = list(my_string)

    for s, e in queries:
        string_array[s:e + 1] = string_array[s:e + 1][::-1]

    return "".join(string_array)
