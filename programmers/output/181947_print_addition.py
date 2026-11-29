"""
문제: 덧셈식 출력하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/181947
유형: 출력
소요 시간: 1분
결과: 성공
접근 방법: f-string 사용
시간복잡도: O(1)
"""

a, b = map(int, input().strip().split(' '))

print(f"{a} + {b} = {a + b}")
