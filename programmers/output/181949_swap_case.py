"""
문제: 대소문자 바꿔서 출력하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181949
유형: 출력
소요 시간: 1분
결과: 성공
접근 방법: swapcase()를 활용해서 대문자는 소문자로, 소문자는 대문자로 변경합니다.
시간복잡도: O(N)
"""

str = input()

print(str.swapcase())
