"""
문제: 글자 이어 붙여 문자열 만들기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181915
유형: 문자열
소요 시간: 1분
결과: 성공
접근 방법: 리스트 컴프리헨션으로 잘라낸 문자 배열을 만들고 join으로 문자열로 형변환하여 반환
시간복잡도: O(N)
"""


def solution(my_string, index_list):
    answer = [my_string[i] for i in index_list]

    return "".join(answer)
