"""
문제: 인덱스 바꾸기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120895
유형: 문자열
소요 시간: 5분
결과: 성공
접근 방법: my_string을 배열로 만들어 join()을 통해 반환한다.
시간복잡도: O(N)
"""


def solution(my_string, num1, num2):
    answer = list(my_string)

    answer[num1] = my_string[num2]
    answer[num2] = my_string[num1]

    return "".join(answer)
