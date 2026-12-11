"""
문제: 글자 지우기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181900
유형: 배열
소요 시간: 4분
결과: 성공
접근 방법: my_string을 배열로 만들어 indices에 해당하는 인덱스를 빈 문자열로 만들고 join으로 빈 문자열을 제외하고 반환하면 된다.
시간복잡도: O(N)
"""


def solution(my_string, indices):
    answer = list(my_string)

    for i in indices:
        answer[i] = ""

    return "".join(answer)
