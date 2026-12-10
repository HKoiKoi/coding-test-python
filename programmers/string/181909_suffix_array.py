"""
문제: 접미사 배열
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181909
유형: 문자열
소요 시간: 3분
결과: 성공
접근 방법: 인덱스로 자른다.
시간복잡도: O(N^2 log N)
"""


# 1. 정답 배열을 빈 배열로 초기화한다.
# 2. 인덱스 0부터 시작해서 my_string의 길이 - 1 까지 반복한다.
# 3. 인덱스부터 잘라서 정답 배열에 넣는다.
# 4. 오름차순 정렬을 하여 반환한다.
def solution(my_string):
    answer = []

    for i in range(len(my_string)):
        answer.append(my_string[i:])

    return sorted(answer)
