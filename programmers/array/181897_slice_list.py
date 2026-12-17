"""
문제: 리스트 자르기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181897
유형: 배열
소요 시간: 4분
결과: 성공
접근 방법: n을 기준으로 분기한다.
시간복잡도: O(N)
"""


# 1. n을 기준으로 분기한다.
# 2. n이 1이면 b번 인덱스까지 잘라 반환한다.
# 3. n이 2이면 a번 인덱스부터 잘라 반환한다.
# 4. n이 3이면 a번 인덱스부터 b번 인덱스까지 잘라 반환한다.
# 5. n이 4이면 a번 인덱스부터 b번 인덱스까지 c 간격으로 잘라 반환한다.
def solution(n, slicer, num_list):
    if n == 1:
        return num_list[:slicer[1] + 1]
    elif n == 2:
        return num_list[slicer[0]:]
    elif n == 3:
        return num_list[slicer[0]:slicer[1] + 1]
    else:
        return num_list[slicer[0]:slicer[1] + 1:slicer[2]]
