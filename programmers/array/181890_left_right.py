"""
문제: 왼쪽 오른쪽
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181890
유형: 배열
소요 시간: 4분
결과: 성공
접근 방법: str_list를 순회하면서 문자가 "l"인지 "r"인지 분기한다.
시간복잡도: O(N)
"""


# 1. str_list를 순회한다.
# 2. 문자가 "l"이면 "l" 직전까지의 문자열을 반환한다.
# 3. 문자가 "r"이면 "r" 이후부터의 문자열을 반환한다.
# 4. 반복문을 빠져나오면 "l"이나 "r"이 문자열에 없으므로 빈 배열을 반환한다.
def solution(str_list):
    for i, str in enumerate(str_list):
        if str == "l":
            return str_list[:i]

        if str == "r":
            return str_list[i + 1:]

    return []
