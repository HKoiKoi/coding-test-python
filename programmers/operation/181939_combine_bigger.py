"""
문제: 더 크게 합치기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181939
유형: 연산
소요 시간: 2분
결과: 성공
접근 방법: 형변환과 max() 사용
시간복잡도: O(N)
"""


# 1. 정수를 문자열로 형변환하여 합친다.
# 2. 합친 것을 다시 정수로 형변환한다.
# 3. 큰 것을 반환한다.
def solution(a, b):
    return max(int(str(a) + str(b)), int(str(b) + str(a)))
