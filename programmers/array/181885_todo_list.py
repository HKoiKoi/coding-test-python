"""
문제: 할 일 목록
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181885
유형: 배열
소요 시간: 2분
결과: 성공
접근 방법: zip()을 사용한다.
시간복잡도: O(N)
"""


def solution(todo_list, finished):
    return [todo for todo, is_finished in zip(todo_list, finished) if not is_finished]
