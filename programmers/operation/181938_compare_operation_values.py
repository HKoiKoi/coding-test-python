"""
문제: 두 수의 연산값 비교하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181938
유형: 연산
소요 시간: 2분
결과: 성공
접근 방법: f-string과 max() 사용
시간복잡도: O(N)
"""


# 1. 정수를 문자열로 형변환해 합친다.
# 2. 다시 정수로 형변환한다.
# 3. 2 * a * b 랑 비교해서 큰 값을 반환한다.
def solution(a, b):
    return max(int(f"{a}{b}"), 2 * a * b)
