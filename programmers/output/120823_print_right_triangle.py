"""
문제: 직각삼각형 출력하기
링크: https://school.programmers.co.kr/learn/courses/30/lessons/120823
유형: 출력
소요 시간: 4분
결과: 성공
접근 방법: 문자열과 정수 곱을 사용함.
시간복잡도: O(N^2)
"""

n = int(input())

for i in range(1, n + 1):
    print("*" * i)
